#!/usr/bin/env python3
"""
Process all book folders to transcribe TOC images and add synopses.
This script processes folders one at a time and can be run incrementally.
"""

import os
import sys
from pathlib import Path
from typing import Optional

# Add the current directory to path to import transcribe_tocs
sys.path.insert(0, str(Path(__file__).parent))
from transcribe_tocs import (
    extract_book_title,
    process_book_folder,
    OCR_AVAILABLE,
    OCR_METHOD,
    OCR_READER,
    validate_and_load_image
)

def extract_text_with_easyocr(image_path: str) -> str:
    """Extract text using EasyOCR."""
    if OCR_READER is None:
        return f"[EasyOCR reader not initialized]"
    
    try:
        img = validate_and_load_image(image_path)
        if img is None:
            return f"[Could not load image: {os.path.basename(image_path)}]"
        
        results = OCR_READER.readtext(img)
        text_lines = []
        for result in results:
            text_lines.append(result[1])
        return '\n'.join(text_lines)
    except Exception as e:
        return f"[Error: {str(e)}]"


def process_single_folder(folder_name: str, synopsis: Optional[str] = None):
    """Process a single book folder."""
    base_dir = Path(__file__).parent
    folder_path = base_dir / folder_name
    
    if not folder_path.exists() or not folder_path.is_dir():
        print(f"Folder not found: {folder_name}")
        return
    
    process_book_folder(folder_path, base_dir, synopsis=synopsis)


if __name__ == "__main__":
    if not OCR_AVAILABLE:
        print("ERROR: No OCR library available!")
        print("Please install: pip install easyocr opencv-python pillow numpy")
        sys.exit(1)
    
    print(f"Using {OCR_METHOD} for OCR")
    if OCR_METHOD == 'easyocr' and OCR_READER is None:
        print("Initializing EasyOCR (this may take a minute)...")
        try:
            import easyocr
            global OCR_READER
            OCR_READER = easyocr.Reader(['en'], gpu=False, verbose=False)
            print("EasyOCR initialized successfully!")
        except Exception as e:
            print(f"Failed to initialize EasyOCR: {e}")
            sys.exit(1)
    
    # Process a specific folder if provided as argument
    if len(sys.argv) > 1:
        folder_name = sys.argv[1]
        process_single_folder(folder_name)
    else:
        print("Usage: python process_all_books.py <folder_name>")
        print("Example: python process_all_books.py AI-Engineering")


