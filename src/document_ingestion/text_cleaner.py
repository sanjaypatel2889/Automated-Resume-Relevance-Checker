import re
from typing import List

def clean_text(text: str) -> str:
    """
    Cleans and normalizes text by converting it to lowercase,
    removing extra whitespace, and standardizing line breaks.
    """
    # Replace various whitespace characters with a single space
    cleaned_text = re.sub(r'\s+', ' ', text)
    # Convert to lowercase to ensure consistency
    cleaned_text = cleaned_text.lower().strip()
    return cleaned_text

if __name__ == '__main__':
    # Simple test case for demonstration
    sample_text = """
    
    This is some sample text.
    It has multiple spaces.    And   a   newline.

    With some other unwanted
    characters.
    """
    
    cleaned_output = clean_text(sample_text)
    print("Original Text:\n\n", sample_text)
    print("\nCleaned Text:\n", cleaned_output)