# 📚 BookBot

BookBot is a simple Python command-line tool that analyzes text files (such as books) and generates a report with:  
- The **total word count**  
- A breakdown of **character frequencies** (letters only, sorted from most to least common)  

This is a great starting project for practicing Python, working with files, functions, and dictionaries.  

---

## 🚀 Features
- Counts the total number of words in a text file.  
- Counts the frequency of each character (case-insensitive).  
- Ignores non-alphabetical characters when reporting frequencies.  
- Displays results in a clean, formatted report.  

---

## 📂 Project Structure
├── main.py # Entry point for running the program
└── stats.py # Utility functions for word and character analysis


---

## ⚙️ Installation
1. Clone the repository or download the files  
2. Ensure you have **Python 3** installed  
3. Place your text file (e.g., `frankenstein.txt`) in the project folder or anywhere accessible  

---

## ▶️ Usage
From the command line, run:

```bash
python3 main.py <path_to_text_file>

Example:
python3 main.py books/frankenstein.txt

📊 Sample Output
============ BOOKBOT ============

 Analyzing book found at books/frankenstein.txt
----------- Word Count ----------
Found 78453 total words
----------- Character Count ----------
e: 46043
t: 32012
a: 29812
o: 27510
n: 27414
...
--- End report ---
