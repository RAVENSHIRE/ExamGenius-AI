#!/usr/bin/env python3
"""
ISBN Book Finder
Scans materials for ISBN numbers and finds free open-source books

Features:
- Extract ISBN numbers from text/PDFs
- Search Open Library, Google Books, and other sources
- Find free/open-source versions
- Download metadata and links

Author: Mike-Shiva
Date: December 2025
"""

import re
import requests
from typing import List, Dict, Optional
import json
from pathlib import Path

class ISBNBookFinder:
    """Find and retrieve information about books using ISBN"""
    
    def __init__(self):
        """Initialize the ISBN book finder"""
        self.open_library_api = "https://openlibrary.org/api/books"
        self.google_books_api = "https://www.googleapis.com/books/v1/volumes"
        
        print("✅ ISBN Book Finder initialized!")
    
    def extract_isbns(self, text: str) -> List[str]:
        """
        Extract ISBN numbers from text
        
        Supports both ISBN-10 and ISBN-13 formats
        
        Args:
            text: Text to search for ISBNs
        
        Returns:
            List of found ISBN numbers
        """
        # ISBN-13 pattern (13 digits, may have hyphens)
        isbn13_pattern = r'(?:ISBN[-]?13|ISBN)?\s*:?\s*(?:97[89][-\s]?(?:\d[-\s]?){9}\d)'
        
        # ISBN-10 pattern (10 digits, may have hyphens)
        isbn10_pattern = r'(?:ISBN[-]?10|ISBN)?\s*:?\s*(?:\d[-\s]?){9}[\dXx]'
        
        isbns = []
        
        # Find ISBN-13
        for match in re.finditer(isbn13_pattern, text, re.IGNORECASE):
            isbn = re.sub(r'[^\d]', '', match.group())
            if len(isbn) == 13:
                isbns.append(isbn)
        
        # Find ISBN-10
        for match in re.finditer(isbn10_pattern, text, re.IGNORECASE):
            isbn = re.sub(r'[^\dXx]', '', match.group()).upper()
            if len(isbn) == 10:
                isbns.append(isbn)
        
        # Remove duplicates while preserving order
        seen = set()
        unique_isbns = []
        for isbn in isbns:
            if isbn not in seen:
                seen.add(isbn)
                unique_isbns.append(isbn)
        
        print(f"📚 Found {len(unique_isbns)} ISBN numbers")
        return unique_isbns
    
    def search_open_library(self, isbn: str) -> Optional[Dict]:
        """
        Search Open Library for book information
        
        Args:
            isbn: ISBN number
        
        Returns:
            Book information dictionary or None
        """
        try:
            url = f"{self.open_library_api}?bibkeys=ISBN:{isbn}&format=json&jscmd=data"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                key = f"ISBN:{isbn}"
                
                if key in data:
                    book = data[key]
                    return {
                        'isbn': isbn,
                        'title': book.get('title', 'Unknown'),
                        'authors': [a['name'] for a in book.get('authors', [])],
                        'publishers': [p['name'] for p in book.get('publishers', [])],
                        'publish_date': book.get('publish_date', 'Unknown'),
                        'subjects': book.get('subjects', []),
                        'cover_url': book.get('cover', {}).get('large', ''),
                        'open_library_url': book.get('url', ''),
                        'source': 'Open Library'
                    }
        except Exception as e:
            print(f"⚠️ Error searching Open Library: {e}")
        
        return None
    
    def search_google_books(self, isbn: str) -> Optional[Dict]:
        """
        Search Google Books for book information
        
        Args:
            isbn: ISBN number
        
        Returns:
            Book information dictionary or None
        """
        try:
            url = f"{self.google_books_api}?q=isbn:{isbn}"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                
                if 'items' in data and len(data['items']) > 0:
                    book = data['items'][0]['volumeInfo']
                    
                    # Check for free PDF availability
                    access_info = data['items'][0].get('accessInfo', {})
                    pdf_available = access_info.get('pdf', {}).get('isAvailable', False)
                    epub_available = access_info.get('epub', {}).get('isAvailable', False)
                    web_reader_link = access_info.get('webReaderLink', '')
                    
                    return {
                        'isbn': isbn,
                        'title': book.get('title', 'Unknown'),
                        'authors': book.get('authors', []),
                        'publisher': book.get('publisher', 'Unknown'),
                        'publish_date': book.get('publishedDate', 'Unknown'),
                        'description': book.get('description', ''),
                        'page_count': book.get('pageCount', 0),
                        'categories': book.get('categories', []),
                        'cover_url': book.get('imageLinks', {}).get('thumbnail', ''),
                        'preview_link': book.get('previewLink', ''),
                        'info_link': book.get('infoLink', ''),
                        'pdf_available': pdf_available,
                        'epub_available': epub_available,
                        'web_reader_link': web_reader_link,
                        'source': 'Google Books'
                    }
        except Exception as e:
            print(f"⚠️ Error searching Google Books: {e}")
        
        return None
    
    def find_free_sources(self, title: str, authors: List[str]) -> List[Dict]:
        """
        Search for free/open-source versions of a book
        
        Args:
            title: Book title
            authors: List of authors
        
        Returns:
            List of free source links
        """
        sources = []
        
        # Search Library Genesis (conceptual - actual implementation would need web scraping)
        sources.append({
            'name': 'Library Genesis',
            'url': f"https://libgen.is/search.php?req={title.replace(' ', '+')}",
            'type': 'Search Link'
        })
        
        # Search Z-Library (conceptual)
        sources.append({
            'name': 'Z-Library',
            'url': f"https://z-lib.org/s/{title.replace(' ', '%20')}",
            'type': 'Search Link'
        })
        
        # Search Project Gutenberg (for older books)
        sources.append({
            'name': 'Project Gutenberg',
            'url': f"https://www.gutenberg.org/ebooks/search/?query={title.replace(' ', '+')}",
            'type': 'Search Link'
        })
        
        # Search Internet Archive
        sources.append({
            'name': 'Internet Archive',
            'url': f"https://archive.org/search.php?query={title.replace(' ', '+')}",
            'type': 'Search Link'
        })
        
        # Search Open Textbook Library (for textbooks)
        sources.append({
            'name': 'Open Textbook Library',
            'url': f"https://open.umn.edu/opentextbooks/SearchResults.aspx?subjectAreaId=0&searchTerm={title.replace(' ', '+')}",
            'type': 'Search Link'
        })
        
        return sources
    
    def get_book_info(self, isbn: str) -> Optional[Dict]:
        """
        Get comprehensive book information from multiple sources
        
        Args:
            isbn: ISBN number
        
        Returns:
            Combined book information
        """
        print(f"\n🔍 Searching for ISBN: {isbn}")
        
        # Try Open Library first
        book_info = self.search_open_library(isbn)
        
        # If not found, try Google Books
        if not book_info:
            book_info = self.search_google_books(isbn)
        
        # If found, add free sources
        if book_info:
            print(f"✅ Found: {book_info['title']}")
            
            title = book_info['title']
            authors = book_info.get('authors', [])
            
            book_info['free_sources'] = self.find_free_sources(title, authors)
            
            return book_info
        else:
            print(f"❌ No information found for ISBN: {isbn}")
            return None
    
    def scan_and_find_books(self, text: str) -> List[Dict]:
        """
        Scan text for ISBNs and find all books
        
        Args:
            text: Text to scan
        
        Returns:
            List of book information dictionaries
        """
        print("\n" + "="*60)
        print("📚 SCANNING FOR BOOKS")
        print("="*60)
        
        # Extract ISBNs
        isbns = self.extract_isbns(text)
        
        if not isbns:
            print("\n❌ No ISBN numbers found in the text")
            return []
        
        # Get information for each ISBN
        books = []
        for isbn in isbns:
            book_info = self.get_book_info(isbn)
            if book_info:
                books.append(book_info)
        
        print(f"\n✅ Found information for {len(books)} books")
        return books
    
    def save_book_list(self, books: List[Dict], filename: str = "found_books.json"):
        """Save found books to a JSON file"""
        filepath = Path("exports") / filename
        filepath.parent.mkdir(exist_ok=True)
        
        with open(filepath, 'w') as f:
            json.dump({
                'count': len(books),
                'books': books
            }, f, indent=2)
        
        print(f"\n💾 Book list saved to: {filepath}")
    
    def print_book_summary(self, books: List[Dict]):
        """Print a nice summary of found books"""
        print("\n" + "="*60)
        print("📚 FOUND BOOKS SUMMARY")
        print("="*60)
        
        for i, book in enumerate(books, 1):
            print(f"\n{i}. {book['title']}")
            print(f"   Authors: {', '.join(book.get('authors', ['Unknown']))}")
            print(f"   ISBN: {book['isbn']}")
            
            if book.get('pdf_available'):
                print(f"   ✅ PDF Available!")
            if book.get('epub_available'):
                print(f"   ✅ EPUB Available!")
            
            print(f"\n   Free Sources:")
            for source in book.get('free_sources', [])[:3]:  # Show first 3
                print(f"   • {source['name']}: {source['url']}")


def main():
    """Command-line interface"""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python isbn_book_finder.py <text_file>")
        print("\nExample:")
        print("  python isbn_book_finder.py syllabus.txt")
        sys.exit(1)
    
    text_file = sys.argv[1]
    
    if not Path(text_file).exists():
        print(f"❌ File not found: {text_file}")
        sys.exit(1)
    
    # Read the file
    with open(text_file, 'r') as f:
        text = f.read()
    
    # Find books
    finder = ISBNBookFinder()
    books = finder.scan_and_find_books(text)
    
    if books:
        finder.print_book_summary(books)
        finder.save_book_list(books)


if __name__ == "__main__":
    main()
