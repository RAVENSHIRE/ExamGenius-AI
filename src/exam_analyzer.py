#!/usr/bin/env python3
"""
Exam Pattern Analyzer
Analyzes past exams to identify patterns and create focused study materials

Features:
- Analyze last 10 exams (focus on last 3)
- Identify frequently tested topics
- Cross-reference with professor's materials
- Generate comprehensive practice exam
- Adaptive learning based on weak areas

Author: Mike-Shiva
Date: December 2025
"""

import os
import json
from typing import List, Dict, Optional
from pathlib import Path
from openai import OpenAI
from collections import Counter
from datetime import datetime

class ExamAnalyzer:
    """Analyze past exams and create targeted study materials"""
    
    def __init__(self):
        """Initialize the exam analyzer"""
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        
        self.client = OpenAI()
        self.model = "gpt-4.1-mini"
        self.exports_dir = Path("exports")
        self.exports_dir.mkdir(exist_ok=True)
        
        print("✅ Exam Analyzer initialized!")
    
    def analyze_single_exam(self, exam_text: str, exam_number: int) -> Dict:
        """
        Analyze a single past exam
        
        Args:
            exam_text: The exam content
            exam_number: Exam number (1-10, where 10 is most recent)
        
        Returns:
            Analysis dictionary with topics, question types, difficulty
        """
        print(f"📝 Analyzing Exam #{exam_number}...")
        
        prompt = f"""You are an expert educator analyzing a past exam to help a student prepare.

Analyze this exam and extract:
1. Main topics covered (list all topics)
2. Question types (multiple choice, short answer, essay, calculations, etc.)
3. Difficulty level of each topic (Easy/Medium/Hard)
4. Key concepts tested
5. Formulas or theories required

Exam Content:
{exam_text}

Return ONLY a JSON object in this exact format:
{{
  "topics": [
    {{"name": "Topic Name", "difficulty": "Medium", "questions": 3}},
    ...
  ],
  "question_types": {{"multiple_choice": 5, "short_answer": 3, "essay": 2}},
  "key_concepts": ["Concept 1", "Concept 2", ...],
  "formulas_needed": ["Formula 1", "Formula 2", ...],
  "overall_difficulty": "Medium"
}}"""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert educator. Always respond with valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=2000
            )
            
            analysis_json = response.choices[0].message.content
            analysis = json.loads(analysis_json)
            analysis['exam_number'] = exam_number
            
            print(f"✅ Exam #{exam_number} analyzed!")
            return analysis
            
        except Exception as e:
            print(f"❌ Error analyzing exam: {e}")
            return {}
    
    def identify_patterns(self, exam_analyses: List[Dict]) -> Dict:
        """
        Identify patterns across multiple exams
        
        Args:
            exam_analyses: List of exam analysis dictionaries
        
        Returns:
            Pattern analysis with frequently tested topics
        """
        print("\n🔍 Identifying patterns across exams...")
        
        # Weight recent exams more heavily (last 3 exams get 3x weight)
        all_topics = []
        all_concepts = []
        
        for analysis in exam_analyses:
            exam_num = analysis.get('exam_number', 0)
            weight = 3 if exam_num >= 8 else 1  # Last 3 exams (8, 9, 10) get 3x weight
            
            # Add topics with weighting
            for topic in analysis.get('topics', []):
                topic_name = topic['name']
                question_count = topic.get('questions', 1)
                all_topics.extend([topic_name] * question_count * weight)
            
            # Add concepts with weighting
            concepts = analysis.get('key_concepts', [])
            all_concepts.extend(concepts * weight)
        
        # Count frequencies
        topic_counts = Counter(all_topics)
        concept_counts = Counter(all_concepts)
        
        # Get top topics and concepts
        top_topics = topic_counts.most_common(10)
        top_concepts = concept_counts.most_common(15)
        
        patterns = {
            'most_tested_topics': [
                {'topic': topic, 'frequency': count, 'percentage': round(count/len(all_topics)*100, 1)}
                for topic, count in top_topics
            ],
            'key_concepts': [
                {'concept': concept, 'frequency': count}
                for concept, count in top_concepts
            ],
            'total_exams_analyzed': len(exam_analyses)
        }
        
        print(f"✅ Patterns identified!")
        return patterns
    
    def cross_reference_materials(self, patterns: Dict, professor_materials: str) -> Dict:
        """
        Cross-reference exam patterns with professor's materials
        
        Args:
            patterns: Pattern analysis from past exams
            professor_materials: Professor's lecture notes, slides, etc.
        
        Returns:
            Focused topics that appear in both exams and materials
        """
        print("\n🔗 Cross-referencing with professor's materials...")
        
        top_topics = [t['topic'] for t in patterns['most_tested_topics']]
        topics_str = ", ".join(top_topics)
        
        prompt = f"""You are helping a student identify the most important topics for an upcoming exam.

The past exams have focused on these topics:
{topics_str}

The professor's recent materials cover:
{professor_materials[:3000]}  # Limit to avoid token limits

Identify which topics from the exams are emphasized in the professor's materials.
Also identify any NEW topics in the professor's materials that might appear on the next exam.

Return ONLY a JSON object:
{{
  "high_priority_topics": [
    {{"topic": "Topic Name", "reason": "Appears in 8/10 exams AND heavily covered in recent lectures"}},
    ...
  ],
  "emerging_topics": [
    {{"topic": "New Topic", "reason": "Not in past exams but emphasized in recent materials"}},
    ...
  ],
  "recommended_focus": ["Topic 1", "Topic 2", ...]
}}"""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert educator. Always respond with valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=1500
            )
            
            cross_ref_json = response.choices[0].message.content
            cross_ref = json.loads(cross_ref_json)
            
            print(f"✅ Cross-reference complete!")
            return cross_ref
            
        except Exception as e:
            print(f"❌ Error cross-referencing: {e}")
            return {}
    
    def generate_comprehensive_exam(
        self,
        patterns: Dict,
        cross_ref: Dict,
        professor_materials: str,
        question_count: int = 20
    ) -> Dict:
        """
        Generate a comprehensive practice exam based on analysis
        
        Args:
            patterns: Pattern analysis
            cross_ref: Cross-reference analysis
            professor_materials: Professor's materials
            question_count: Number of questions to generate
        
        Returns:
            Complete practice exam with questions and answers
        """
        print(f"\n📋 Generating comprehensive {question_count}-question exam...")
        
        high_priority = [t['topic'] for t in cross_ref.get('high_priority_topics', [])]
        emerging = [t['topic'] for t in cross_ref.get('emerging_topics', [])]
        
        prompt = f"""You are an expert educator creating a comprehensive practice exam.

Based on analysis of 10 past exams (emphasizing the last 3), create a {question_count}-question practice exam.

HIGH PRIORITY TOPICS (must include):
{', '.join(high_priority)}

EMERGING TOPICS (include some):
{', '.join(emerging)}

PROFESSOR'S RECENT MATERIALS:
{professor_materials[:2000]}

Create a balanced exam with:
- 60% questions on high-priority topics
- 20% questions on emerging topics
- 20% questions on other important concepts

Include various question types:
- Multiple choice
- Short answer
- Problem-solving/calculations
- Essay/conceptual

Return ONLY a JSON array:
[
  {{
    "question_number": 1,
    "type": "multiple_choice",
    "topic": "Topic Name",
    "difficulty": "Medium",
    "question": "Question text...",
    "options": ["A) ...", "B) ...", "C) ...", "D) ..."],
    "correct_answer": "B",
    "explanation": "Detailed explanation...",
    "learning_objective": "What this tests"
  }},
  {{
    "question_number": 2,
    "type": "short_answer",
    "topic": "Topic Name",
    "difficulty": "Hard",
    "question": "Question text...",
    "sample_answer": "Expected answer...",
    "key_points": ["Point 1", "Point 2"],
    "learning_objective": "What this tests"
  }},
  ...
]"""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert educator creating practice exams. Always respond with valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.5,
                max_tokens=4000
            )
            
            exam_json = response.choices[0].message.content
            questions = json.loads(exam_json)
            
            exam = {
                'created': datetime.now().isoformat(),
                'total_questions': len(questions),
                'based_on_exams': patterns.get('total_exams_analyzed', 0),
                'questions': questions
            }
            
            print(f"✅ Comprehensive exam generated with {len(questions)} questions!")
            return exam
            
        except Exception as e:
            print(f"❌ Error generating exam: {e}")
            return {}
    
    def create_study_breakdown(self, exam: Dict, patterns: Dict) -> str:
        """
        Create a study breakdown with active learning strategies
        
        Args:
            exam: Generated practice exam
            patterns: Pattern analysis
        
        Returns:
            Markdown-formatted study breakdown
        """
        print("\n📊 Creating study breakdown...")
        
        # Group questions by topic
        topics = {}
        for q in exam.get('questions', []):
            topic = q.get('topic', 'General')
            if topic not in topics:
                topics[topic] = []
            topics[topic].append(q)
        
        # Create breakdown
        breakdown = f"""# Study Breakdown & Active Learning Plan

**Created:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  
**Based on:** {patterns.get('total_exams_analyzed', 0)} past exams (emphasizing last 3)  
**Practice Questions:** {exam.get('total_questions', 0)}

---

## 📊 Topic Distribution

"""
        
        # Add topic breakdown
        for topic, questions in sorted(topics.items(), key=lambda x: len(x[1]), reverse=True):
            count = len(questions)
            percentage = round(count / exam.get('total_questions', 1) * 100, 1)
            
            breakdown += f"\n### {topic}\n"
            breakdown += f"- **Questions:** {count} ({percentage}%)\n"
            breakdown += f"- **Difficulty:** "
            
            difficulties = [q.get('difficulty', 'Medium') for q in questions]
            difficulty_count = Counter(difficulties)
            breakdown += f"{dict(difficulty_count)}\n"
            
            breakdown += f"- **Question Numbers:** {', '.join([str(q['question_number']) for q in questions])}\n"
        
        # Add study strategy
        breakdown += f"""

---

## 🎯 Active Learning Strategy

### Phase 1: Understanding (Days 1-3)
1. **Read & Summarize:** Review professor's materials on each topic
2. **Concept Mapping:** Create visual connections between concepts
3. **Self-Explanation:** Explain each concept in your own words

### Phase 2: Practice (Days 4-6)
1. **Attempt Practice Exam:** Take the exam without looking at answers
2. **Identify Weak Areas:** Note which questions you struggled with
3. **Targeted Review:** Focus on topics where you scored <70%

### Phase 3: Mastery (Days 7-10)
1. **Retake Weak Questions:** Focus on previously incorrect answers
2. **Teach Someone:** Explain difficult concepts to a study partner
3. **Create Your Own Questions:** Generate similar questions to test yourself

---

## 📈 Progress Tracking

Use this checklist to track your progress:

"""
        
        # Add checklist for each topic
        for topic in sorted(topics.keys()):
            breakdown += f"\n### {topic}\n"
            breakdown += f"- [ ] Reviewed professor's materials\n"
            breakdown += f"- [ ] Created summary/notes\n"
            breakdown += f"- [ ] Answered practice questions (Score: ___/%)\n"
            breakdown += f"- [ ] Reviewed incorrect answers\n"
            breakdown += f"- [ ] Can explain to others\n"
        
        breakdown += f"""

---

## 💡 Active Learning Techniques

### Retrieval Practice
- Close your notes and try to recall key concepts
- Use flashcards for definitions and formulas
- Take practice quizzes without looking at answers

### Spaced Repetition
- Review Day 1 material on Days 2, 4, 7, 14
- Don't cram - spread learning over multiple sessions
- Use increasing intervals between reviews

### Elaboration
- Ask "why" and "how" for each concept
- Connect new information to what you already know
- Create examples and analogies

### Interleaving
- Mix different topics in one study session
- Don't study one topic for hours straight
- Alternate between topics to improve retention

---

## 🎓 Exam Day Preparation

### 3 Days Before
- [ ] Take full practice exam under timed conditions
- [ ] Score yourself honestly
- [ ] Review all incorrect answers

### 1 Day Before
- [ ] Light review only (no new material)
- [ ] Review formula sheet
- [ ] Get 8 hours of sleep

### Exam Day
- [ ] Eat a good breakfast
- [ ] Arrive 15 minutes early
- [ ] Stay calm and confident
- [ ] Trust your preparation

---

**Good luck! You've got this! 🚀**
"""
        
        print("✅ Study breakdown created!")
        return breakdown
    
    def save_analysis(self, patterns: Dict, cross_ref: Dict, exam: Dict, breakdown: str, filename_base: str):
        """Save all analysis results"""
        
        # Save patterns
        with open(self.exports_dir / f"{filename_base}_patterns.json", 'w') as f:
            json.dump(patterns, f, indent=2)
        
        # Save cross-reference
        with open(self.exports_dir / f"{filename_base}_cross_reference.json", 'w') as f:
            json.dump(cross_ref, f, indent=2)
        
        # Save exam
        with open(self.exports_dir / f"{filename_base}_practice_exam.json", 'w') as f:
            json.dump(exam, f, indent=2)
        
        # Save breakdown
        with open(self.exports_dir / f"{filename_base}_study_breakdown.md", 'w') as f:
            f.write(breakdown)
        
        print(f"\n💾 All analysis saved to exports/ with prefix '{filename_base}_'")


def main():
    """Command-line interface for exam analyzer"""
    print("\n" + "="*60)
    print("📚 EXAM PATTERN ANALYZER")
    print("="*60)
    print("\nThis tool analyzes past exams to create targeted study materials.")
    print("\nYou'll need:")
    print("1. Text from past exams (last 10, focusing on last 3)")
    print("2. Professor's recent materials (lectures, slides, notes)")
    print("\n" + "="*60)
    
    try:
        analyzer = ExamAnalyzer()
    except ValueError as e:
        print(f"\n❌ Error: {e}")
        return
    
    # Get exam files
    print("\n📁 Enter paths to past exam files (one per line, press Enter twice when done):")
    print("   (Most recent exam should be last)")
    exam_files = []
    while True:
        line = input().strip()
        if line == "":
            break
        if Path(line).exists():
            exam_files.append(line)
        else:
            print(f"   ⚠️ File not found: {line}")
    
    if not exam_files:
        print("\n❌ No exam files provided")
        return
    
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
    
    # Get professor's materials
    print("\n📁 Enter path to professor's materials file:")
    prof_file = input().strip()
    
    if Path(prof_file).exists():
        with open(prof_file, 'r') as f:
            prof_materials = f.read()
        
        # Cross-reference
        cross_ref = analyzer.cross_reference_materials(patterns, prof_materials)
        
        # Generate comprehensive exam
        question_count = int(input("\nHow many questions for practice exam? (default 20): ").strip() or "20")
        exam = analyzer.generate_comprehensive_exam(patterns, cross_ref, prof_materials, question_count)
        
        # Create study breakdown
        breakdown = analyzer.create_study_breakdown(exam, patterns)
        
        # Save everything
        filename_base = input("\nFilename prefix for exports: ").strip() or "exam_analysis"
        analyzer.save_analysis(patterns, cross_ref, exam, breakdown, filename_base)
        
        print("\n✅ Analysis complete! Check the exports/ directory.")
    else:
        print(f"\n❌ Professor's materials file not found: {prof_file}")


if __name__ == "__main__":
    main()
