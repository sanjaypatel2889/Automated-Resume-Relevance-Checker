import json
import sys
from pathlib import Path
from typing import List, Dict

# This is the crucial fix. It allows us to import modules from the 'src' directory
# by adding the project's root to the Python path.
project_root = Path(__file__).resolve().parents[1]
sys.path.append(str(project_root))

# Now, we can perform direct imports from our source modules
from src.document_ingestion.file_reader import read_file
from src.document_ingestion.jd_parser import parse_jd
from src.document_ingestion.resume_parser import parse_resume

def ingest_data():
    """
    Main function to orchestrate the data ingestion pipeline.
    It reads all resume and JD files, parses them, and saves the structured
    output to the data/processed directory.
    """
    data_dir = project_root / 'data'
    jd_dir = data_dir / 'JD'
    resumes_dir = data_dir / 'Resumes'
    processed_dir = data_dir / 'processed'

    # Ensure the processed directory exists
    processed_dir.mkdir(exist_ok=True)
    
    print(f"Project root: {project_root}")
    print("Starting data ingestion process...")

    # --- 2. Process JDs ---
    jds_data = []
    print("\nProcessing Job Descriptions...")
    # Loop through all files in the JD directory
    for file_path in jd_dir.glob('*.pdf'):
        try:
            raw_text = read_file(file_path)
            if raw_text:
                parsed_jds_list = parse_jd(raw_text)
                jds_data.extend(parsed_jds_list)
                print(f"  - Successfully processed JD: {file_path.name}")
        except Exception as e:
            print(f"  - Failed to process JD {file_path.name}: {e}")

    # --- 3. Process Resumes ---
    resumes_data = []
    print("\nProcessing Resumes...")
    # Loop through all files in the resumes directory that are not in the processed folder.
    # The glob pattern will handle both .pdf and .docx files
    for file_path in resumes_dir.glob('*'):
        if file_path.suffix.lower() in ['.pdf', '.docx']:
            try:
                raw_text = read_file(file_path)
                if raw_text:
                    parsed_resume = parse_resume(raw_text)
                    if parsed_resume:
                        resumes_data.append(parsed_resume)
                        print(f"  - Successfully processed resume: {file_path.name}")
            except Exception as e:
                print(f"  - Failed to process resume {file_path.name}: {e}")

    # --- 4. Save to JSON Files ---
    print("\nSaving structured data to the processed directory...")
    
    jds_output_path = processed_dir / 'parsed_jds.json'
    with open(jds_output_path, 'w', encoding='utf-8') as f:
        json.dump(jds_data, f, indent=4)
    print(f"  - JDs saved to: {jds_output_path}")

    resumes_output_path = processed_dir / 'parsed_resumes.json'
    with open(resumes_output_path, 'w', encoding='utf-8') as f:
        json.dump(resumes_data, f, indent=4)
    print(f"  - Resumes saved to: {resumes_output_path}")

    print("\nData ingestion pipeline completed successfully!")

if __name__ == '__main__':
    ingest_data()
