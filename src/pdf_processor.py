#!/usr/bin/env python3
"""
PDF Processor for AI Study Assistant
Extracts text from PDF files for summarization and study aid generation

Author: Mike-Shiva
Date: December 2025
"""

import sys
from pathlib import Path
from typing import Optional
import PyPDF2

class PDFProcessor:
    """Extract text from PDF files"""
    
    def __init__(self):
        """Initialize PDF processor"""
        pass
    
    def extract_text(self, pdf_path: str) -> Optional[str]:
        """
        Extract all text from a PDF file
        
        Args:
            pdf_path: Path to the PDF file
        
        Returns:
            Extracted text or None if error
        """
        try:
            print(f"📄 Reading PDF: {pdf_path}")
            
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                num_pages = len(pdf_reader.pages)
                
                print(f"📖 Found {num_pages} pages")
                
                text = ""
                for page_num in range(num_pages):
                    page = pdf_reader.pages[page_num]
                    text += page.extract_text() + "\n\n"
                
                print(f"✅ Extracted {len(text)} characters")
                return text
                
        except Exception as e:
            print(f"❌ Error reading PDF: {e}")
            return None
    
    def extract_pages(self, pdf_path: str, start_page: int, end_page: int) -> Optional[str]:
        """
        Extract text from specific pages
        
        Args:
            pdf_path: Path to the PDF file
            start_page: Starting page (1-indexed)
            end_page: Ending page (1-indexed)
        
        Returns:
            Extracted text or None if error
        """
        try:
            print(f"📄 Reading pages {start_page}-{end_page} from: {pdf_path}")
            
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                
                text = ""
                for page_num in range(start_page - 1, end_page):
                    if page_num < len(pdf_reader.pages):
                        page = pdf_reader.pages[page_num]
                        text += page.extract_text() + "\n\n"
                
                print(f"✅ Extracted {len(text)} characters")
                return text
                
        except Exception as e:
            print(f"❌ Error reading PDF: {e}")
            return None


def main():
    """Command-line interface for PDF processing"""
    if len(sys.argv) < 2:
        print("Usage: python pdf_processor.py <pdf_file> [start_page] [end_page]")
        print("\nExample:")
        print("  python pdf_processor.py lecture_notes.pdf")
        print("  python pdf_processor.py textbook.pdf 10 20")
        sys.exit(1)
    
    pdf_path = sys.argv[1]
    
    if not Path(pdf_path).exists():
        print(f"❌ File not found: {pdf_path}")
        sys.exit(1)
    
    processor = PDFProcessor()
    
    if len(sys.argv) == 4:
        # Extract specific pages
        start_page = int(sys.argv[2])
        end_page = int(sys.argv[3])
        text = processor.extract_pages(pdf_path, start_page, end_page)
    else:
        # Extract all pages
        text = processor.extract_text(pdf_path)
    
    if text:
        print("\n" + "="*60)
        print("EXTRACTED TEXT:")
        print("="*60)
        print(text[:1000])  # Print first 1000 characters
        if len(text) > 1000:
            print("\n... (truncated)")
        
        # Save to file
        output_path = Path(pdf_path).stem + "_extracted.txt"
        with open(output_path, 'w') as f:
            f.write(text)
        print(f"\n💾 Full text saved to: {output_path}")


if __name__ == "__main__":
    main()
