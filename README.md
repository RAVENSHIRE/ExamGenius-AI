# 🎓 AI Study Assistant

**An AI-powered study tool to help you ace your exams using GPT-4.**

Automatically generate summaries, flashcards, and practice quizzes from your study materials. Get instant answers to your questions. Track your progress.

---

## ✨ Features

- **📝 Smart Summarization:** Convert long lecture notes and textbooks into concise, easy-to-understand summaries
- **🎴 Flashcard Generation:** Automatically create high-quality flashcards from any study material
- **📋 Practice Quizzes:** Generate multiple-choice quizzes to test your knowledge
- **💡 Q&A Assistant:** Ask questions and get detailed explanations
- **📄 PDF Support:** Extract text from PDF files (lecture slides, textbooks, papers)
- **💾 Export Everything:** Save summaries, flashcards, and quizzes for later review

---

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or download this repository
cd AI-Study-Assistant

# Install dependencies
pip install -r requirements.txt

# Set your OpenAI API key
export OPENAI_API_KEY='your-key-here'
```

### 2. Run the Assistant

```bash
python src/study_assistant.py
```

### 3. Choose Your Task

```
🎓 AI STUDY ASSISTANT 🎓
==============================================================

What would you like to do?

1. Summarize study material
2. Generate flashcards
3. Create a practice quiz
4. Ask a question
5. Exit
```

---

## 📖 Usage Examples

### Example 1: Summarize Lecture Notes

```bash
$ python src/study_assistant.py

Enter your choice (1-5): 1

📝 SUMMARIZE STUDY MATERIAL
Subject: Statistics
Paste your study material (press Enter twice when done):

The normal distribution is a probability distribution that is symmetric
about the mean. It is defined by two parameters: mean (μ) and standard
deviation (σ). The empirical rule states that approximately 68% of data
falls within 1 standard deviation, 95% within 2, and 99.7% within 3.

[Press Enter twice]

📝 Summarizing Statistics material...
✅ Summary created!

==============================================================
SUMMARY:
==============================================================

**Normal Distribution Overview**

The normal distribution is a fundamental probability distribution in
statistics characterized by its symmetric, bell-shaped curve centered
around the mean (μ).

**Key Parameters:**
- Mean (μ): The center point of the distribution
- Standard Deviation (σ): Measures the spread of the data

**The Empirical Rule (68-95-99.7 Rule):**
This rule describes how data is distributed in a normal distribution:
- 68% of data falls within ±1σ of the mean
- 95% of data falls within ±2σ of the mean
- 99.7% of data falls within ±3σ of the mean

This rule is essential for understanding data spread and making
statistical inferences.

Save summary? (y/n): y
Filename: statistics_normal_distribution
💾 Summary saved to: exports/statistics_normal_distribution.md
```

### Example 2: Generate Flashcards

```bash
Enter your choice (1-5): 2

🎴 GENERATE FLASHCARDS
Subject: Financial Accounting
Number of flashcards: 5
Paste your study material...

[Material about accounting equation, debits/credits, etc.]

🎴 Generating 5 flashcards for Financial Accounting...
✅ Created 5 flashcards!

==============================================================
FLASHCARDS:
==============================================================

1. Q: What is the fundamental accounting equation?
   A: Assets = Liabilities + Equity

2. Q: What are debits and credits?
   A: Debits increase asset and expense accounts; credits increase
      liability, equity, and revenue accounts.

[...]

Save flashcards? (y/n): y
Filename: accounting_basics
💾 Flashcards saved to: exports/accounting_basics.json
```

### Example 3: Process a PDF

```bash
# Extract text from entire PDF
python src/pdf_processor.py lecture_notes.pdf

# Extract specific pages (e.g., pages 10-20)
python src/pdf_processor.py textbook.pdf 10 20

# Output saved to: lecture_notes_extracted.txt
```

Then use the extracted text with the study assistant!

---

## 📁 Project Structure

```
AI-Study-Assistant/
├── src/
│   ├── study_assistant.py    # Main application
│   └── pdf_processor.py       # PDF text extraction
├── data/                      # Your study materials (PDFs, notes)
├── exports/                   # Generated summaries, flashcards, quizzes
├── tests/                     # Unit tests
├── docs/                      # Additional documentation
├── README.md                  # This file
└── requirements.txt           # Python dependencies
```

---

## 🛠️ Requirements

- Python 3.8+
- OpenAI API key (get one at https://platform.openai.com/api-keys)

### Python Packages

```
openai>=1.6.0
PyPDF2>=3.0.0
python-dotenv>=1.0.0
```

Install with:
```bash
pip install -r requirements.txt
```

---

## 💡 Pro Tips

### For Best Results

1. **Be Specific:** When asking for summaries or flashcards, provide focused material on a single topic
2. **Quality Over Quantity:** Better to summarize one chapter well than an entire textbook poorly
3. **Review AI Output:** Always review and verify the generated content
4. **Combine Methods:** Use summaries for overview, flashcards for memorization, quizzes for testing

### Study Workflow

1. **Extract:** Use PDF processor to extract text from lecture slides
2. **Summarize:** Create concise summaries of each topic
3. **Flashcards:** Generate flashcards for key concepts
4. **Quiz:** Test yourself with practice quizzes
5. **Review:** Revisit weak areas with Q&A assistant

---

## 📊 Supported Subjects

This tool works for ANY subject, but is especially effective for:

- **Statistics** - Formulas, distributions, hypothesis testing
- **Financial Accounting** - Equations, ratios, financial statements
- **Business/ERP** - Concepts, processes, terminology
- **English** - Grammar rules, essay structure, vocabulary
- **Science** - Definitions, processes, theories
- **History** - Events, dates, key figures
- **And more!**

---

## 🎯 Use Cases

### Before Class
- Summarize assigned readings
- Generate preview flashcards

### After Class
- Summarize lecture notes
- Create flashcards for new concepts
- Generate practice questions

### Before Exams
- Create comprehensive review summaries
- Generate large flashcard sets
- Take practice quizzes
- Ask clarifying questions

---

## ⚙️ Configuration

### API Settings

Edit the `study_assistant.py` file to customize:

```python
self.model = "gpt-4.1-mini"  # Change to gpt-4 for better quality
```

### Output Directories

- **Summaries:** Saved as Markdown (.md) in `exports/`
- **Flashcards:** Saved as JSON in `exports/`
- **Quizzes:** Saved as JSON in `exports/`

---

## 🆘 Troubleshooting

### "OPENAI_API_KEY not found"

**Solution:** Set your API key:
```bash
export OPENAI_API_KEY='sk-your-key-here'
```

Or create a `.env` file:
```
OPENAI_API_KEY=sk-your-key-here
```

### "ModuleNotFoundError: No module named 'openai'"

**Solution:** Install dependencies:
```bash
pip install -r requirements.txt
```

### PDF extraction returns gibberish

**Solution:** Some PDFs are scanned images. Use OCR tools like `pytesseract` for image-based PDFs.

### AI responses are too short/long

**Solution:** Adjust `max_tokens` in the code:
```python
max_tokens=1500  # Increase for longer responses
```

---

## 📝 Examples of Generated Content

### Summary Example

```markdown
# Study Summary

**Created:** 2025-12-05 10:30:00

---

**Hypothesis Testing in Statistics**

Hypothesis testing is a statistical method used to make decisions about
population parameters based on sample data...

**Key Concepts:**
1. Null Hypothesis (H₀): The default assumption
2. Alternative Hypothesis (H₁): What we're testing for
3. p-value: Probability of observing results if H₀ is true
4. Significance level (α): Threshold for rejecting H₀ (usually 0.05)

**Steps:**
1. State hypotheses
2. Choose significance level
3. Calculate test statistic
4. Find p-value
5. Make decision (reject or fail to reject H₀)
```

### Flashcard Example (JSON)

```json
{
  "created": "2025-12-05T10:30:00",
  "count": 3,
  "flashcards": [
    {
      "question": "What is a Type I error?",
      "answer": "Rejecting the null hypothesis when it is actually true (false positive)"
    },
    {
      "question": "What is a Type II error?",
      "answer": "Failing to reject the null hypothesis when it is actually false (false negative)"
    },
    {
      "question": "What does a p-value of 0.03 mean?",
      "answer": "There is a 3% probability of observing the results if the null hypothesis is true"
    }
  ]
}
```

---

## 🌟 Tips for Exam Success

1. **Start Early:** Don't wait until the night before
2. **Active Recall:** Use flashcards and quizzes, not just reading
3. **Spaced Repetition:** Review material at increasing intervals
4. **Understand, Don't Memorize:** Use the Q&A feature to truly understand concepts
5. **Practice:** Generate multiple quizzes and test yourself

---

## 🤝 Contributing

This is a personal study tool, but feel free to:
- Fork and customize for your needs
- Add new features (e.g., spaced repetition tracking)
- Improve PDF extraction
- Add support for other file formats

---

## ⚖️ Disclaimer

**This is a study aid, not a replacement for learning.**

- Always verify AI-generated content
- Use as a supplement to your own studying
- Don't rely solely on summaries - read the full material
- Academic integrity is your responsibility

---

## 📞 Support

For issues or questions:
- Check the troubleshooting section
- Review OpenAI API documentation
- Ask in study/programming communities

---

## 🎓 Good Luck!

With consistent use of this tool alongside dedicated studying, you'll be well-prepared for your exams.

**Remember:** The AI is a tool to enhance your learning, not replace it. Active engagement with the material is key to success!

---

*Created by Mike-Shiva with Manus AI | December 2025*
