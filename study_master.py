#!/usr/bin/env python3
"""
Study Master - Integrated AI Study Assistant
Complete exam preparation system with all features

Features:
- Summarize materials
- Generate flashcards and quizzes
- Find books by ISBN
- Analyze past exams
- Generate comprehensive practice exams
- Active learning breakdown

Author: Mike-Shiva
Date: December 2025
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from study_assistant import AIStudyAssistant
from isbn_book_finder import ISBNBookFinder
from exam_analyzer import ExamAnalyzer
from pdf_processor import PDFProcessor

def print_banner():
    """Print application banner"""
    print("\n" + "="*70)
    print(" " * 20 + "🎓 STUDY MASTER 🎓")
    print("="*70)
    print("\n  Your Complete AI-Powered Exam Preparation System")
    print("\n" + "="*70)

def main_menu():
    """Display main menu"""
    print("\n📚 What would you like to do?\n")
    print("  BASIC TOOLS:")
    print("  1. Summarize study material")
    print("  2. Generate flashcards")
    print("  3. Create practice quiz")
    print("  4. Ask a question")
    print()
    print("  ADVANCED TOOLS:")
    print("  5. Find books by ISBN")
    print("  6. Extract text from PDF")
    print("  7. Analyze past exams (create comprehensive practice exam)")
    print()
    print("  8. Exit")
    print("\n" + "="*70)

def run_basic_assistant():
    """Run the basic study assistant"""
    from study_assistant import interactive_mode
    interactive_mode()

def run_isbn_finder():
    """Run ISBN book finder"""
    print("\n" + "="*70)
    print("📚 ISBN BOOK FINDER")
    print("="*70)
    
    print("\nOptions:")
    print("1. Scan a text file for ISBNs")
    print("2. Search for a specific ISBN")
    
    choice = input("\nChoice (1-2): ").strip()
    
    finder = ISBNBookFinder()
    
    if choice == "1":
        filepath = input("\nEnter path to text file: ").strip()
        if Path(filepath).exists():
            with open(filepath, 'r') as f:
                text = f.read()
            books = finder.scan_and_find_books(text)
            if books:
                finder.print_book_summary(books)
                
                save = input("\nSave book list? (y/n): ").strip().lower()
                if save == 'y':
                    filename = input("Filename (without extension): ").strip()
                    finder.save_book_list(books, f"{filename}.json")
        else:
            print(f"❌ File not found: {filepath}")
    
    elif choice == "2":
        isbn = input("\nEnter ISBN number: ").strip()
        book = finder.get_book_info(isbn)
        if book:
            finder.print_book_summary([book])

def run_pdf_processor():
    """Run PDF text extractor"""
    print("\n" + "="*70)
    print("📄 PDF TEXT EXTRACTOR")
    print("="*70)
    
    filepath = input("\nEnter path to PDF file: ").strip()
    
    if not Path(filepath).exists():
        print(f"❌ File not found: {filepath}")
        return
    
    processor = PDFProcessor()
    
    extract_all = input("\nExtract all pages? (y/n): ").strip().lower()
    
    if extract_all == 'y':
        text = processor.extract_text(filepath)
    else:
        start = int(input("Start page: ").strip())
        end = int(input("End page: ").strip())
        text = processor.extract_pages(filepath, start, end)
    
    if text:
        print("\n" + "="*70)
        print("EXTRACTED TEXT (first 1000 characters):")
        print("="*70)
        print(text[:1000])
        if len(text) > 1000:
            print("\n... (truncated)")
        
        # Save to file
        output_path = Path(filepath).stem + "_extracted.txt"
        with open(output_path, 'w') as f:
            f.write(text)
        print(f"\n💾 Full text saved to: {output_path}")
        
        # Ask if they want to use it with study assistant
        use_now = input("\nUse this text with Study Assistant now? (y/n): ").strip().lower()
        if use_now == 'y':
            print("\nWhat would you like to do with this text?")
            print("1. Summarize")
            print("2. Generate flashcards")
            print("3. Create quiz")
            
            action = input("\nChoice (1-3): ").strip()
            
            assistant = AIStudyAssistant()
            subject = input("Subject: ").strip() or "General"
            
            if action == "1":
                summary = assistant.summarize_text(text, subject)
                print("\n" + "="*70)
                print("SUMMARY:")
                print("="*70)
                print(summary)
                
                save = input("\nSave summary? (y/n): ").strip().lower()
                if save == 'y':
                    filename = input("Filename: ").strip()
                    assistant.save_summary(summary, filename)
            
            elif action == "2":
                count = int(input("Number of flashcards: ").strip() or "10")
                flashcards = assistant.generate_flashcards(text, subject, count)
                
                print("\n" + "="*70)
                print("FLASHCARDS:")
                print("="*70)
                for i, card in enumerate(flashcards, 1):
                    print(f"\n{i}. Q: {card['question']}")
                    print(f"   A: {card['answer']}")
                
                save = input("\nSave flashcards? (y/n): ").strip().lower()
                if save == 'y':
                    filename = input("Filename: ").strip()
                    assistant.save_flashcards(flashcards, filename)
            
            elif action == "3":
                questions = int(input("Number of questions: ").strip() or "5")
                quiz = assistant.generate_quiz(text, subject, questions)
                
                print("\n" + "="*70)
                print("PRACTICE QUIZ:")
                print("="*70)
                for i, q in enumerate(quiz, 1):
                    print(f"\n{i}. {q['question']}")
                    for opt in q['options']:
                        print(f"   {opt}")
                
                save = input("\nSave quiz? (y/n): ").strip().lower()
                if save == 'y':
                    filename = input("Filename: ").strip()
                    assistant.save_quiz(quiz, filename)

def run_exam_analyzer():
    """Run comprehensive exam analyzer"""
    print("\n" + "="*70)
    print("📊 EXAM PATTERN ANALYZER")
    print("="*70)
    print("\nThis creates a comprehensive practice exam based on:")
    print("• Analysis of past 10 exams (emphasizing last 3)")
    print("• Cross-reference with professor's materials")
    print("• Active learning breakdown")
    print("\n" + "="*70)
    
    try:
        analyzer = ExamAnalyzer()
    except ValueError as e:
        print(f"\n❌ Error: {e}")
        print("\nPlease set your OPENAI_API_KEY environment variable")
        return
    
    # Get exam files
    print("\n📁 Enter paths to past exam files:")
    print("   (One per line, most recent last, press Enter twice when done)\n")
    
    exam_files = []
    while True:
        line = input("   ").strip()
        if line == "":
            if len(exam_files) > 0:
                break
            else:
                continue
        if Path(line).exists():
            exam_files.append(line)
            print(f"   ✅ Added: {Path(line).name}")
        else:
            print(f"   ⚠️ File not found: {line}")
    
    if not exam_files:
        print("\n❌ No exam files provided")
        return
    
    print(f"\n📚 Analyzing {len(exam_files)} exams...")
    
    # Analyze each exam
    exam_analyses = []
    for i, exam_file in enumerate(exam_files, 1):
        with open(exam_file, 'r') as f:
            exam_text = f.read()
        analysis = analyzer.analyze_single_exam(exam_text, i)
        if analysis:
            exam_analyses.append(analysis)
    
    # Identify patterns
    patterns = analyzer.identify_patterns(exam_analyses)
    
    # Show top topics
    print("\n" + "="*70)
    print("📊 MOST TESTED TOPICS:")
    print("="*70)
    for topic in patterns['most_tested_topics'][:5]:
        print(f"  • {topic['topic']}: {topic['percentage']}% of questions")
    
    # Get professor's materials
    print("\n📁 Enter path to professor's materials (lectures, slides, notes):")
    prof_file = input("   ").strip()
    
    if not Path(prof_file).exists():
        print(f"\n❌ File not found: {prof_file}")
        return
    
    with open(prof_file, 'r') as f:
        prof_materials = f.read()
    
    print("\n🔗 Cross-referencing with professor's materials...")
    cross_ref = analyzer.cross_reference_materials(patterns, prof_materials)
    
    # Show high-priority topics
    print("\n" + "="*70)
    print("🎯 HIGH-PRIORITY TOPICS FOR NEXT EXAM:")
    print("="*70)
    for topic in cross_ref.get('high_priority_topics', [])[:5]:
        print(f"  • {topic['topic']}")
        print(f"    → {topic['reason']}")
    
    # Generate comprehensive exam
    question_count = input("\n📋 How many questions for practice exam? (default 20): ").strip()
    question_count = int(question_count) if question_count else 20
    
    print(f"\n🔨 Generating comprehensive {question_count}-question exam...")
    exam = analyzer.generate_comprehensive_exam(patterns, cross_ref, prof_materials, question_count)
    
    # Create study breakdown
    print("\n📊 Creating active learning breakdown...")
    breakdown = analyzer.create_study_breakdown(exam, patterns)
    
    # Save everything
    filename_base = input("\n💾 Filename prefix for exports: ").strip() or "exam_analysis"
    analyzer.save_analysis(patterns, cross_ref, exam, breakdown, filename_base)
    
    print("\n" + "="*70)
    print("✅ ANALYSIS COMPLETE!")
    print("="*70)
    print(f"\nCheck the exports/ directory for:")
    print(f"  • {filename_base}_patterns.json")
    print(f"  • {filename_base}_cross_reference.json")
    print(f"  • {filename_base}_practice_exam.json")
    print(f"  • {filename_base}_study_breakdown.md")
    print("\n📖 Read the study_breakdown.md for your personalized study plan!")

def main():
    """Main application loop"""
    print_banner()
    
    while True:
        main_menu()
        choice = input("Enter your choice (1-8): ").strip()
        
        if choice == "1" or choice == "2" or choice == "3" or choice == "4":
            run_basic_assistant()
        
        elif choice == "5":
            run_isbn_finder()
        
        elif choice == "6":
            run_pdf_processor()
        
        elif choice == "7":
            run_exam_analyzer()
        
        elif choice == "8":
            print("\n👋 Good luck with your exams! You've got this! 🚀\n")
            break
        
        else:
            print("\n❌ Invalid choice. Please enter 1-8.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
