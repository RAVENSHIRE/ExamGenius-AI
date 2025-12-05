#!/usr/bin/env python3
"""
AI Study Assistant
Helps you ace your exams using AI-powered summarization, flashcards, and quizzes

Features:
- Summarize PDFs, documents, and lecture notes
- Generate flashcards from any material
- Create practice quizzes
- Answer questions about your study materials
- Track your progress

Author: Mike-Shiva
Date: December 2025
"""

import os
import sys
from pathlib import Path
from typing import List, Dict, Optional
from openai import OpenAI
import json
from datetime import datetime

class AIStudyAssistant:
    """AI-powered study assistant for exam preparation"""
    
    def __init__(self):
        """Initialize the study assistant"""
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        
        self.client = OpenAI()
        self.model = "gpt-4.1-mini"
        self.data_dir = Path("data")
        self.exports_dir = Path("exports")
        
        # Create directories if they don't exist
        self.data_dir.mkdir(exist_ok=True)
        self.exports_dir.mkdir(exist_ok=True)
        
        print("✅ AI Study Assistant initialized!")
    
    def summarize_text(self, text: str, subject: str = "General") -> str:
        """
        Summarize study material using AI
        
        Args:
            text: The text to summarize
            subject: The subject area (Statistics, Accounting, etc.)
        
        Returns:
            Concise summary of the material
        """
        print(f"📝 Summarizing {subject} material...")
        
        prompt = f"""You are an expert tutor helping a student prepare for their {subject} exam.

Summarize the following study material in a clear, concise way that highlights:
1. Key concepts and definitions
2. Important formulas (if any)
3. Main ideas and takeaways
4. Connections between concepts

Make it easy to understand and remember.

Material:
{text}

Provide a well-structured summary:"""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert tutor who creates excellent study summaries."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=1500
            )
            
            summary = response.choices[0].message.content
            print("✅ Summary created!")
            return summary
            
        except Exception as e:
            print(f"❌ Error creating summary: {e}")
            return ""
    
    def generate_flashcards(self, text: str, subject: str = "General", count: int = 10) -> List[Dict]:
        """
        Generate flashcards from study material
        
        Args:
            text: The text to create flashcards from
            subject: The subject area
            count: Number of flashcards to generate
        
        Returns:
            List of flashcard dictionaries with 'question' and 'answer'
        """
        print(f"🎴 Generating {count} flashcards for {subject}...")
        
        prompt = f"""You are an expert tutor creating flashcards for a {subject} exam.

Based on the following material, create {count} high-quality flashcards that test understanding of key concepts.

Material:
{text}

Return ONLY a JSON array of flashcards in this exact format:
[
  {{"question": "What is...", "answer": "..."}},
  {{"question": "Define...", "answer": "..."}},
  ...
]

Make questions clear and answers concise but complete."""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert tutor who creates effective flashcards. Always respond with valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.5,
                max_tokens=2000
            )
            
            flashcards_json = response.choices[0].message.content
            flashcards = json.loads(flashcards_json)
            
            print(f"✅ Created {len(flashcards)} flashcards!")
            return flashcards
            
        except Exception as e:
            print(f"❌ Error creating flashcards: {e}")
            return []
    
    def generate_quiz(self, text: str, subject: str = "General", questions: int = 5) -> List[Dict]:
        """
        Generate a practice quiz from study material
        
        Args:
            text: The text to create quiz from
            subject: The subject area
            questions: Number of questions to generate
        
        Returns:
            List of quiz questions with multiple choice options
        """
        print(f"📋 Generating {questions}-question quiz for {subject}...")
        
        prompt = f"""You are an expert tutor creating a practice quiz for a {subject} exam.

Based on the following material, create {questions} multiple-choice questions that test understanding.

Material:
{text}

Return ONLY a JSON array in this exact format:
[
  {{
    "question": "What is...",
    "options": ["A) ...", "B) ...", "C) ...", "D) ..."],
    "correct_answer": "A",
    "explanation": "..."
  }},
  ...
]

Make questions challenging but fair."""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert tutor who creates effective quizzes. Always respond with valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.5,
                max_tokens=2500
            )
            
            quiz_json = response.choices[0].message.content
            quiz = json.loads(quiz_json)
            
            print(f"✅ Created {len(quiz)} quiz questions!")
            return quiz
            
        except Exception as e:
            print(f"❌ Error creating quiz: {e}")
            return []
    
    def answer_question(self, question: str, context: str = "", subject: str = "General") -> str:
        """
        Answer a study question using AI
        
        Args:
            question: The question to answer
            context: Optional context/study material
            subject: The subject area
        
        Returns:
            Detailed answer to the question
        """
        print(f"💡 Answering your {subject} question...")
        
        if context:
            prompt = f"""You are an expert tutor helping a student with {subject}.

Context/Study Material:
{context}

Student's Question:
{question}

Provide a clear, detailed answer that:
1. Directly answers the question
2. Explains the reasoning
3. Provides examples if helpful
4. Connects to key concepts

Answer:"""
        else:
            prompt = f"""You are an expert tutor helping a student with {subject}.

Student's Question:
{question}

Provide a clear, detailed answer that explains the concept thoroughly.

Answer:"""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": f"You are an expert {subject} tutor who provides clear, helpful explanations."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=1000
            )
            
            answer = response.choices[0].message.content
            print("✅ Answer provided!")
            return answer
            
        except Exception as e:
            print(f"❌ Error answering question: {e}")
            return ""
    
    def save_flashcards(self, flashcards: List[Dict], filename: str):
        """Save flashcards to a file"""
        filepath = self.exports_dir / f"{filename}.json"
        with open(filepath, 'w') as f:
            json.dump({
                'created': datetime.now().isoformat(),
                'count': len(flashcards),
                'flashcards': flashcards
            }, f, indent=2)
        print(f"💾 Flashcards saved to: {filepath}")
    
    def save_quiz(self, quiz: List[Dict], filename: str):
        """Save quiz to a file"""
        filepath = self.exports_dir / f"{filename}.json"
        with open(filepath, 'w') as f:
            json.dump({
                'created': datetime.now().isoformat(),
                'questions': len(quiz),
                'quiz': quiz
            }, f, indent=2)
        print(f"💾 Quiz saved to: {filepath}")
    
    def save_summary(self, summary: str, filename: str):
        """Save summary to a markdown file"""
        filepath = self.exports_dir / f"{filename}.md"
        with open(filepath, 'w') as f:
            f.write(f"# Study Summary\n\n")
            f.write(f"**Created:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(f"---\n\n")
            f.write(summary)
        print(f"💾 Summary saved to: {filepath}")


def interactive_mode():
    """Run the study assistant in interactive mode"""
    print("\n" + "="*60)
    print("🎓 AI STUDY ASSISTANT 🎓")
    print("="*60)
    print("\nWelcome! I'm here to help you ace your exams.")
    print("\nWhat would you like to do?")
    print("\n1. Summarize study material")
    print("2. Generate flashcards")
    print("3. Create a practice quiz")
    print("4. Ask a question")
    print("5. Exit")
    print("\n" + "="*60)
    
    try:
        assistant = AIStudyAssistant()
    except ValueError as e:
        print(f"\n❌ Error: {e}")
        print("\nPlease set your OPENAI_API_KEY environment variable:")
        print("export OPENAI_API_KEY='your-key-here'")
        return
    
    while True:
        print("\n")
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == "1":
            # Summarize
            print("\n📝 SUMMARIZE STUDY MATERIAL")
            subject = input("Subject (e.g., Statistics, Accounting): ").strip() or "General"
            print("\nPaste your study material (press Enter twice when done):")
            lines = []
            while True:
                line = input()
                if line == "" and len(lines) > 0 and lines[-1] == "":
                    break
                lines.append(line)
            text = "\n".join(lines[:-1])  # Remove last empty line
            
            if text:
                summary = assistant.summarize_text(text, subject)
                print("\n" + "="*60)
                print("SUMMARY:")
                print("="*60)
                print(summary)
                
                save = input("\nSave summary? (y/n): ").strip().lower()
                if save == 'y':
                    filename = input("Filename (without extension): ").strip()
                    assistant.save_summary(summary, filename)
        
        elif choice == "2":
            # Flashcards
            print("\n🎴 GENERATE FLASHCARDS")
            subject = input("Subject: ").strip() or "General"
            count = int(input("Number of flashcards (default 10): ").strip() or "10")
            print("\nPaste your study material (press Enter twice when done):")
            lines = []
            while True:
                line = input()
                if line == "" and len(lines) > 0 and lines[-1] == "":
                    break
                lines.append(line)
            text = "\n".join(lines[:-1])
            
            if text:
                flashcards = assistant.generate_flashcards(text, subject, count)
                print("\n" + "="*60)
                print("FLASHCARDS:")
                print("="*60)
                for i, card in enumerate(flashcards, 1):
                    print(f"\n{i}. Q: {card['question']}")
                    print(f"   A: {card['answer']}")
                
                save = input("\nSave flashcards? (y/n): ").strip().lower()
                if save == 'y':
                    filename = input("Filename (without extension): ").strip()
                    assistant.save_flashcards(flashcards, filename)
        
        elif choice == "3":
            # Quiz
            print("\n📋 CREATE PRACTICE QUIZ")
            subject = input("Subject: ").strip() or "General"
            questions = int(input("Number of questions (default 5): ").strip() or "5")
            print("\nPaste your study material (press Enter twice when done):")
            lines = []
            while True:
                line = input()
                if line == "" and len(lines) > 0 and lines[-1] == "":
                    break
                lines.append(line)
            text = "\n".join(lines[:-1])
            
            if text:
                quiz = assistant.generate_quiz(text, subject, questions)
                print("\n" + "="*60)
                print("PRACTICE QUIZ:")
                print("="*60)
                for i, q in enumerate(quiz, 1):
                    print(f"\n{i}. {q['question']}")
                    for opt in q['options']:
                        print(f"   {opt}")
                    print(f"\n   Correct: {q['correct_answer']}")
                    print(f"   Explanation: {q['explanation']}")
                
                save = input("\nSave quiz? (y/n): ").strip().lower()
                if save == 'y':
                    filename = input("Filename (without extension): ").strip()
                    assistant.save_quiz(quiz, filename)
        
        elif choice == "4":
            # Ask question
            print("\n💡 ASK A QUESTION")
            subject = input("Subject: ").strip() or "General"
            question = input("Your question: ").strip()
            
            if question:
                answer = assistant.answer_question(question, "", subject)
                print("\n" + "="*60)
                print("ANSWER:")
                print("="*60)
                print(answer)
        
        elif choice == "5":
            print("\n👋 Good luck with your exams!")
            break
        
        else:
            print("\n❌ Invalid choice. Please enter 1-5.")


if __name__ == "__main__":
    interactive_mode()
