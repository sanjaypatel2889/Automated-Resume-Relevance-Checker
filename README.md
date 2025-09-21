# Automated Resume Relevance Checker

### Project Overview
This project is an AI-powered system designed to automate the evaluation of job applications. It addresses the challenge of manually reviewing thousands of resumes against specific job descriptions. The system combines modern LLM technology with traditional rule-based methods to provide a comprehensive and accurate relevance check.

### Key Features
- **Hybrid Scoring:** Calculates a relevance score (0-100) by combining:
  - **Hard Match:** Keyword-based checks for essential skills and qualifications.
  - **Soft Match:** Semantic analysis using LLM embeddings to understand the contextual fit.
- **Actionable Feedback:** Generates a verdict (High, Medium, or Low suitability) and provides personalized, actionable feedback to help candidates improve their resumes.
- **Automated Parsing:** Extracts and structures data from various document formats (PDF, DOCX) for both resumes and job descriptions.
- **Web Dashboard:** A user-friendly Streamlit dashboard for recruiters to upload documents and view results.

### Tech Stack
- **Backend:** Python, LangChain (for LLM orchestration).
- **Core Algorithms:** BM25 (for hard matching), OpenAI Embeddings + Cosine Similarity (for soft matching).
- **Frontend:** Streamlit.
- **Parsing:** PyMuPDF, `python-docx`.
- **Secrets Management:** `python-dotenv` for local use, `st.secrets` for deployment.

### How to Run the Project
1.  **Clone the Repository:**
    `git clone https://github.com/your-username/Automated-Resume-Relevance-Checker.git`
2.  **Install Dependencies:**
    `pip install -r requirements.txt`
3.  **Set up API Key:**
    Create a `.env` file in the project root with your OpenAI API key:
    `OPENAI_API_KEY="your_api_key_here"`
4.  **Launch the App:**
    `streamlit run app.py`

### Project Structure
- `app.py`: The main Streamlit application file.
- `src/`: Contains all the core logic and modular components.
- `scripts/`: Contains utility scripts, such as `ingest_data.py`.
- `data/`: Contains raw and processed resumes and job descriptions.