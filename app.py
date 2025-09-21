import streamlit as st
import json
import sys
from pathlib import Path
from typing import Dict, List, Any
import pandas as pd
import re

# Set page configuration for a wider layout and a professional look
st.set_page_config(layout="wide", page_title="Innomatics AI Recruiter", page_icon="🤖")

# --- Set Up Backend Path for Module Imports ---
# This is crucial for Streamlit to find our modules correctly
project_root = Path(__file__).resolve().parents[0]
sys.path.append(str(project_root))

from src.relevance.relevance_analyzer import analyze_relevance_for_ui
from scripts.ingest_data import ingest_data

# --- UI & Layout Logic ---
def get_verdict_badge(verdict: str) -> str:
    """Returns an emoji and colored text for the verdict."""
    if verdict.lower() == "high":
        return "🟢 High"
    elif verdict.lower() == "medium":
        return "🟡 Medium"
    elif verdict.lower() == "low":
        return "🔴 Low"
    else:
        return "⚪ N/A"

def display_main_dashboard(results: List[Dict]):
    """Displays the main results table."""
    st.header("Candidate Relevance Dashboard")
    st.markdown("Here is the automated relevance check for the submitted resumes. The table is sorted by score.")

    if not results:
        st.info("No resumes have been analyzed yet. Upload a JD and some resumes to begin!")
        return

    df = pd.DataFrame(results)
    df['verdict_badge'] = df['verdict'].apply(get_verdict_badge)
    
    # Custom styling for the table with a progress bar for scores
    st.dataframe(
        df[["resume_name", "final_score", "verdict_badge", "missing_skills"]].sort_values(
            by="final_score", ascending=False
        ),
        use_container_width=True,
        hide_index=True,
        column_order=["final_score", "verdict_badge", "resume_name", "missing_skills"],
        column_config={
            "final_score": st.column_config.ProgressColumn(
                "Score",
                help="Relevance score (0-100)",
                min_value=0,
                max_value=100,
                format="%d%%",
            ),
            "verdict_badge": st.column_config.TextColumn(
                "Verdict",
                help="Suitability verdict for the role",
            ),
            "resume_name": st.column_config.TextColumn(
                "Resume Name",
                help="The name of the candidate's resume file",
            ),
            "missing_skills": st.column_config.ListColumn(
                "Missing Skills",
                help="Skills from the JD not found on the resume",
                width="medium"
            )
        }
    )

    st.markdown("---")

    # Display detailed feedback for each candidate
    st.subheader("Detailed Feedback")
    for result in results:
        with st.expander(f"**{result['resume_name']}** - Verdict: **{result['verdict_badge']}** (Score: {result['final_score']}%)"):
            st.markdown(f"**Feedback:**\n\n{result['feedback']}")
            st.markdown(f"**Missing Skills:** {', '.join(result['missing_skills']) if result['missing_skills'] else 'None'}")
            st.markdown("---")


def display_about_page():
    """Displays the project objectives and info."""
    st.header("Project Objectives")
    st.info("The Automated Resume Relevance Check System is designed to solve the challenges of manual resume evaluation, providing a scalable and consistent solution for the Innomatics team.")
    
    st.markdown("""
    **Our system's core objectives:**
    - **Automate** resume evaluation against job requirements.
    - Generate a **Relevance Score (0-100)** for each resume.
    - Highlight gaps like **missing skills, certifications, or projects**.
    - Provide a fit verdict (**High / Medium / Low**) to recruiters.
    - Offer **personalized improvement feedback** to students.
    - Store evaluations in a web-based dashboard accessible to the placement team.
    """)
    st.markdown("---")
    st.markdown("#### The Tech Stack")
    st.markdown("""
    - **Frontend:** Streamlit for an interactive dashboard.
    - **Backend:** Python, LangChain, OpenAI.
    - **Parsing:** PyMuPDF, python-docx for text extraction.
    - **Scoring:** A hybrid approach combining keyword matching and LLM semantic analysis.
    - **Embeddings:** OpenAI Embeddings for contextual understanding.
    """)


# --- Main App Execution ---
st.title("Innomatics AI Recruiter")
st.subheader("Automated Resume Relevance Check System")

# Create tabs for the dashboard and a page to explain the project
tab1, tab2 = st.tabs(["Dashboard", "About the System"])

with st.sidebar:
    st.header("Controls & Uploads")
    
    st.markdown("### Job Description")
    jd_file = st.file_uploader("Upload a Job Description (PDF)", type="pdf", key="jd_uploader")
    
    st.markdown("### Resumes")
    resume_files = st.file_uploader("Upload Resumes (PDF/DOCX)", type=["pdf", "docx"], accept_multiple_files=True, key="resume_uploader")
    
    st.markdown("---")
    if st.button("Start Relevance Analysis", use_container_width=True, type="primary"):
        if jd_file and resume_files:
            with st.spinner('Analyzing resumes and JDs... This may take a moment.'):
                results = analyze_relevance_for_ui(jd_file, resume_files)
                st.session_state.results = results
                st.success("Analysis complete!")
        else:
            st.warning("Please upload a Job Description and at least one Resume.")

with tab1:
    if 'results' in st.session_state:
        display_main_dashboard(st.session_state.results)
    else:
        st.info("Upload files and click 'Start Relevance Analysis' in the sidebar to view the dashboard.")

with tab2:
    display_about_page()