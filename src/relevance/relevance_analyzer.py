import json
import sys
from pathlib import Path
from typing import Dict, List, Any
import re
import streamlit as st
from langchain_community.llms import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
import os

# Get the project's root directory and add it to the system path
project_root = Path(__file__).resolve().parents[2]
sys.path.append(str(project_root))

# --- Correct Imports ---
from src.embeddings.embedder import Embedder
from src.relevance.scorer import Scorer
from src.document_ingestion.file_reader import read_file
from src.document_ingestion.resume_parser import parse_resume
from src.document_ingestion.jd_parser import parse_jd

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

# Instantiate core components
llm = OpenAI(api_key=st.secrets["OPENAI_API_KEY"], model_name="gpt-3.5-turbo-instruct")
embedder = Embedder()
scorer = Scorer()

def get_verdict_badge(verdict: str) -> str:
    """Returns an emoji for the verdict, which will be used in the dashboard."""
    if verdict.lower() == "high":
        return "🟢 High"
    elif verdict.lower() == "medium":
        return "🟡 Medium"
    elif verdict.lower() == "low":
        return "🔴 Low"
    else:
        return "⚪ N/A"

def analyze_relevance_for_ui(jd_file: Any, resume_files: List[Any]) -> List[Dict]:
    """
    Orchestrates the relevance analysis for the Streamlit UI.
    Accepts Streamlit UploadedFile objects directly.
    """
    
    st.info("Starting relevance analysis... This may take a moment.")
    
    # Process the single JD file
    jd_text = read_file(jd_file)
    parsed_jd_list = parse_jd(jd_text)
    
    if not parsed_jd_list:
        st.error("Failed to parse the job description. Please try again.")
        return []

    # Select the first JD for analysis from the list
    # For a more advanced app, we could let the user choose which JD to analyze
    main_jd = parsed_jd_list[0]
    
    results = []
    # Loop through all uploaded resume files
    for resume_file in resume_files:
        try:
            # Read the file and parse it
            resume_text = read_file(resume_file)
            parsed_resume = parse_resume(resume_text)
            
            # --- Generate Embeddings for Soft Match ---
            jd_embedding = embedder.create_embeddings([main_jd.get('raw_text', '')])[0]
            resume_embedding = embedder.create_embeddings([parsed_resume.get('raw_text', '')])[0]
            
            # --- Perform Hybrid Scoring ---
            hard_score_data = scorer.hard_match_score(parsed_resume, main_jd)
            hard_score = hard_score_data['score']
            semantic_score = scorer.semantic_match_score(resume_embedding, jd_embedding)
            final_score = scorer.get_final_score(hard_score, semantic_score)
            
            # --- Get Verdict and Feedback with LLM ---
            prompt = PromptTemplate(
                input_variables=["jd_text", "resume_text", "final_score", "missing_skills"],
                template=(
                    "You are an expert resume evaluator. Given the following job description and resume, "
                    "provide a suitability verdict (High, Medium, Low) and actionable feedback.\n\n"
                    "Job Description:\n{jd_text}\n\n"
                    "Resume:\n{resume_text}\n\n"
                    "Relevance Score: {final_score}\n"
                    "Missing Skills (from keyword check): {missing_skills}\n\n"
                    "Provide your analysis in the following format:\n"
                    "Verdict: [High/Medium/Low]\n"
                    "Feedback: [Personalized, actionable feedback for the student.]\n\n"
                )
            )
            chain = LLMChain(llm=llm, prompt=prompt)
            llm_output = chain.run(
                jd_text=main_jd['raw_text'],
                resume_text=parsed_resume['raw_text'],
                final_score=final_score,
                missing_skills=', '.join(hard_score_data['missing_skills'])
            )
            
            # Extract the verdict from the LLM output
            verdict = re.search(r'Verdict:\s*\[(High|Medium|Low)\]', llm_output).group(1) if re.search(r'Verdict:\s*\[(High|Medium|Low)\]', llm_output) else "N/A"

            results.append({
                "resume_name": resume_file.name,
                "final_score": final_score,
                "verdict": verdict,
                "verdict_badge": get_verdict_badge(verdict),
                "feedback": llm_output,
                "missing_skills": hard_score_data['missing_skills'],
            })
        except Exception as e:
            st.error(f"Error processing {resume_file.name}: {e}")
            continue
            
    return results
