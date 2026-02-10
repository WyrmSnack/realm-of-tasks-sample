#!/usr/bin/env python3
"""
Script to transcribe table of contents from book images using OCR
and create markdown files with synopsis and TOC.
"""

import os
import re
from pathlib import Path
from typing import List, Optional
import json
import cv2
import numpy as np

# Try multiple OCR libraries
OCR_AVAILABLE = False
OCR_METHOD = None
OCR_READER = None

try:
    import easyocr
    OCR_AVAILABLE = True
    OCR_METHOD = 'easyocr'
    print("Using EasyOCR for text extraction")
    # Initialize reader once
    try:
        OCR_READER = easyocr.Reader(['en'], gpu=False, verbose=False)
    except Exception as e:
        print(f"Warning: Could not initialize EasyOCR reader: {e}")
        OCR_AVAILABLE = False
except ImportError:
    try:
        import pytesseract
        from PIL import Image
        OCR_AVAILABLE = True
        OCR_METHOD = 'pytesseract'
        print("Using pytesseract for text extraction")
    except ImportError:
        OCR_AVAILABLE = False
        print("Warning: No OCR library available. Install with: pip install easyocr OR pip install pytesseract pillow")

# Pre-populated synopses from web research
BOOK_SYNOPSES = {
    "AI Engineering": "Recent breakthroughs in AI have not only increased demand for AI products, they've also lowered the barriers to entry for those who want to build AI products. The model-as-a-service approach has transformed AI from an esoteric discipline into a powerful development tool that anyone can use. Everyone, including those with minimal or no prior AI experience, can now leverage AI models to build applications. In this book, author Chip Huyen discusses AI engineering: the process of building applications with readily available foundation models.",
    "AI Systems Performance Engineering": "Elevate your AI system performance capabilities with this definitive guide to maximizing efficiency across every layer of your AI infrastructure. In today's era of ever-growing generative models, AI Systems Performance Engineering provides engineers, researchers, and developers with a hands-on set of actionable optimization strategies. Learn to co-optimize hardware, software, and algorithms to build resilient, scalable, and cost-effective AI systems that excel in both training and inference. Authored by Chris Fregly, a performance-focused engineering and product leader, this resource transforms complex AI systems into streamlined, high-impact AI solutions.",
    "Automate The Boring Stuff With Python": "Automate the Boring Stuff with Python teaches you how to use Python to write programs that do in minutes what would take you hours to do by hand. This practical guide shows you how to automate common tasks like searching for files, updating spreadsheets, sending emails, and filling out forms. Perfect for beginners, this book focuses on practical applications rather than abstract concepts, helping you become productive quickly.",
    "Deep Learning With Python": "Deep Learning with Python introduces the field of deep learning using the Python language and the powerful Keras library. Written by Keras creator François Chollet, this book builds your understanding through intuitive explanations and practical examples. You'll learn how to build neural networks, work with computer vision and natural language processing, and understand the theory behind deep learning.",
    "Designing Data Intensive Applications": "Designing Data-Intensive Applications explores the fundamental principles behind reliable, scalable, and maintainable systems. Author Martin Kleppmann examines the key ideas, algorithms, and trade-offs used in modern distributed systems, helping you make informed decisions about architecture and technology choices. This book is essential for anyone building applications that need to handle large amounts of data.",
    "Fluent Python": "Fluent Python helps you write more Pythonic code by exploring the Python language's best features. Author Luciano Ramalho guides you through Python's core language features and libraries, showing you how to write code that's both efficient and readable. This book is for intermediate Python programmers who want to deepen their understanding of the language.",
    "Hands On Machine Learning": "Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow provides a practical, end-to-end approach to machine learning. Author Aurélien Géron uses concrete examples, minimal theory, and production-ready Python frameworks to help you build intelligent systems. The book covers both the fundamentals and advanced techniques, making it suitable for both beginners and experienced practitioners.",
    "Generative Deep Learning": "Generative Deep Learning teaches you how to build and train generative models using deep learning. Author David Foster explores various generative modeling techniques including VAEs, GANs, and autoregressive models. This book provides both theoretical understanding and practical implementation guidance for creating models that can generate new, realistic data.",
}


def extract_book_title(folder_name: str) -> str:
    """Extract a clean book title from folder name."""
    # Replace hyphens with spaces and clean up
    title = folder_name.replace('-', ' ')
    # Handle special cases
    title = title.replace('_', ' ')
    # Capitalize properly
    words = title.split()
    title = ' '.join(word.capitalize() for word in words)
    return title


def search_book_synopsis(book_title: str) -> Optional[str]:
    """Search for book synopsis using pre-populated database or return None for manual addition."""
    # Check pre-populated synopses first
    if book_title in BOOK_SYNOPSES:
        return BOOK_SYNOPSES[book_title]
    
    # Try fuzzy matching
    for key, synopsis in BOOK_SYNOPSES.items():
        if key.lower() in book_title.lower() or book_title.lower() in key.lower():
            return synopsis
    
    # Return None - synopsis will be added via web search in main processing
    return None


def validate_and_load_image(image_path: str):
    """Validate and load image, handling various formats."""
    try:
        # Use PIL first as it's more reliable
        from PIL import Image
        pil_img = Image.open(image_path)
        
        # Convert to RGB if necessary
        if pil_img.mode != 'RGB':
            pil_img = pil_img.convert('RGB')
        
        # Convert PIL to numpy array for EasyOCR
        img_array = np.array(pil_img)
        
        # EasyOCR can work with numpy arrays directly
        return img_array
    except Exception as e:
        print(f"    Warning: Could not load image {os.path.basename(image_path)}: {e}")
        return None


def extract_text_from_image(image_path: str) -> str:
    """Extract text from an image using OCR. Returns all text found in the image."""
    if not OCR_AVAILABLE:
        return f"[OCR not available - image: {os.path.basename(image_path)}]"
    
    try:
        if OCR_METHOD == 'easyocr':
            if OCR_READER is None:
                return f"[EasyOCR reader not initialized - image: {os.path.basename(image_path)}]"
            
            # Load image using PIL (more reliable)
            from PIL import Image
            try:
                pil_img = Image.open(image_path)
                if pil_img.mode != 'RGB':
                    pil_img = pil_img.convert('RGB')
                img_array = np.array(pil_img)
            except Exception as e:
                print(f"    Error loading image {os.path.basename(image_path)}: {e}")
                return f"[Could not load image: {os.path.basename(image_path)}]"
            
            # Use EasyOCR to extract text
            try:
                # Get detailed results with bounding boxes and confidence
                results = OCR_READER.readtext(img_array, detail=1)
                # Combine all detected text, preserving structure
                text_lines = []
                for (bbox, text_result, confidence) in results:
                    if text_result and text_result.strip() and confidence > 0.3:
                        text_lines.append(text_result.strip())
                
                # Join with newlines to preserve structure
                text = '\n'.join(text_lines)
                
                return text if text else f"[No text detected in {os.path.basename(image_path)}]"
            except Exception as e:
                print(f"    Error in EasyOCR processing {os.path.basename(image_path)}: {e}")
                return f"[Error extracting text from {os.path.basename(image_path)}: {str(e)}]"
            
        elif OCR_METHOD == 'pytesseract':
            from PIL import Image
            image = Image.open(image_path)
            # Use pytesseract to extract text with better configuration
            text = pytesseract.image_to_string(image, lang='eng', config='--psm 6')
            return text
        else:
            return f"[Unknown OCR method - image: {os.path.basename(image_path)}]"
    except Exception as e:
        print(f"    Error processing {os.path.basename(image_path)}: {e}")
        return f"[Error extracting text from {os.path.basename(image_path)}: {str(e)}]"


def has_ocr_errors(markdown_file: Path) -> bool:
    """Check if a markdown file contains OCR errors that indicate failed extraction."""
    if not markdown_file.exists():
        return True  # File doesn't exist, needs processing
    
    try:
        content = markdown_file.read_text(encoding='utf-8')
        # Check for common error patterns
        error_patterns = [
            '[Error extracting text from',
            '[OCR not available',
            '[Could not load image',
            '[EasyOCR reader not initialized',
            'tesseract is not installed',
            '[Unknown OCR method',
        ]
        
        for pattern in error_patterns:
            if pattern in content:
                return True
        
        # Check if TOC section is empty or only has error messages
        if '## Table of Contents' in content:
            toc_start = content.find('## Table of Contents')
            toc_content = content[toc_start:]
            # If TOC only contains error messages or is very short, consider it failed
            if len(toc_content) < 100 or all(line.strip().startswith('[') for line in toc_content.split('\n') if line.strip()):
                return True
        
        return False
    except Exception as e:
        print(f"    Warning: Could not read {markdown_file.name}: {e}")
        return True  # If we can't read it, assume it needs processing


def get_book_synopsis_from_web(book_title: str) -> Optional[str]:
    """Get book synopsis from web search. This will be called externally."""
    # This function is a placeholder - actual web search will be done via web_search tool
    return None


def process_book_folder(folder_path: Path, base_dir: Path, synopsis: Optional[str] = None, force_reprocess: bool = False) -> None:
    """Process all images in a book folder and create markdown file."""
    folder_name = folder_path.name
    book_title = extract_book_title(folder_name)
    output_file = folder_path / f"{folder_name}.md"
    
    # Check if markdown file exists and if it has errors
    needs_processing = force_reprocess
    existing_toc = ""
    if not needs_processing and output_file.exists():
        if not has_ocr_errors(output_file):
            # Check if synopsis is missing
            content = output_file.read_text(encoding='utf-8')
            if '*Synopsis to be added.*' not in content and '## Synopsis' in content:
                print(f"\nSkipping {book_title} (already processed successfully)")
                return
            else:
                # File exists but missing synopsis - extract existing TOC and add synopsis
                print(f"\nUpdating synopsis for: {book_title}")
                needs_processing = False  # Don't re-process images, just update synopsis
                # Extract existing TOC from file
                if '## Table of Contents' in content:
                    toc_start = content.find('## Table of Contents')
                    existing_toc = content[toc_start + len('## Table of Contents'):].strip()
                else:
                    existing_toc = ""
                    needs_processing = True  # No TOC found, need to process
        else:
            print(f"\nRe-processing {book_title} (previous extraction had errors)")
            needs_processing = True
    else:
        print(f"\nProcessing: {book_title}")
        needs_processing = True
    
    # Process images if needed
    combined_text = ""
    if needs_processing:
        # Get all JPG images in the folder (case insensitive)
        image_files = sorted(list(folder_path.glob('*.jpg')) + list(folder_path.glob('*.JPG')))
        if not image_files:
            print(f"  No JPG images found in {folder_name}")
            return
        
        print(f"  Found {len(image_files)} images")
        
        # Extract text from all images
        all_text = []
        for img_file in image_files:
            print(f"  Processing {img_file.name}...")
            text = extract_text_from_image(str(img_file))
            if text and text.strip() and not text.startswith("[Error") and not text.startswith("[OCR not available") and not text.startswith("[No text detected"):
                all_text.append(text)
            elif text and text.strip() and not text.startswith("[No text detected"):
                print(f"    Warning: {img_file.name} had errors, but some text extracted")
                all_text.append(text)
            elif text.startswith("[No text detected"):
                print(f"    Warning: {img_file.name} - no text detected")
        
        if not all_text:
            print(f"  Warning: No text extracted from any images in {folder_name}")
            return
        
        # Combine all text
        combined_text = "\n\n".join(all_text)
    else:
        # Use existing TOC
        combined_text = existing_toc
    
    # Use provided synopsis or search for it
    if synopsis is None:
        synopsis = search_book_synopsis(book_title)
    
    # Create markdown content
    markdown_content = f"# {book_title}\n\n"
    
    if synopsis:
        markdown_content += f"## Synopsis\n\n{synopsis}\n\n"
    else:
        markdown_content += f"## Synopsis\n\n*Synopsis to be added.*\n\n"
    
    markdown_content += "## Table of Contents\n\n"
    markdown_content += combined_text
    
    # Write markdown file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(markdown_content)
    
    if needs_processing:
        print(f"  ✓ Created: {output_file}")
    else:
        print(f"  ✓ Updated: {output_file}")


def main():
    """Main processing function."""
    # Get the script directory (should be in Book Library root)
    script_dir = Path(__file__).parent.absolute()
    base_dir = script_dir
    
    print(f"Processing book folders in: {base_dir}")
    
    # Initialize OCR if needed
    global OCR_READER
    if OCR_METHOD == 'easyocr' and OCR_READER is None:
        print("\nInitializing EasyOCR (this may take a minute on first run)...")
        try:
            OCR_READER = easyocr.Reader(['en'], gpu=False, verbose=False)
            print("EasyOCR initialized successfully!\n")
        except Exception as e:
            print(f"ERROR: Failed to initialize EasyOCR: {e}")
            print("Please ensure EasyOCR is installed: pip install easyocr opencv-python pillow numpy")
            return
    
    # Get all directories (excluding Library Screenshots and __pycache__)
    folders_to_process = [
        d for d in base_dir.iterdir()
        if d.is_dir() and d.name != "Library Screenshots" and d.name != "__pycache__"
    ]
    
    print(f"Found {len(folders_to_process)} folders to process\n")
    
    # Process each folder
    for i, folder in enumerate(sorted(folders_to_process), 1):
        print(f"[{i}/{len(folders_to_process)}] ", end="")
        process_book_folder(folder, base_dir)
    
    print("\n" + "="*60)
    print("Processing complete!")
    print("="*60)


if __name__ == "__main__":
    main()

