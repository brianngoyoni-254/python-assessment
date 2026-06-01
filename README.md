
#  News Article Text Analysis (Python Assessment)

##  Project Overview

This project is a Python-based text analysis tool developed as part of a summative lab assignment.  
It processes a provided news article and extracts insights using basic natural language processing techniques.

The program performs the following tasks:
- Counts occurrences of a specific word
- Identifies the most common word in the text
- Calculates average word length
- Counts paragraphs
- Counts sentences

---

## Features

### 1. count_specific_word(text, search_word)
Counts how many times a word appears in the text (case-insensitive).

### 2. identify_most_common_word(text)
Returns the most frequently occurring word in the text.

### 3. calculate_average_word_length(text)
Computes the average length of words in the text (excluding punctuation).

### 4. count_paragraphs(text)
Counts paragraphs based on blank line separation.

### 5. count_sentences(text)
Counts sentences based on punctuation marks like `.`, `!`, and `?`.

---

##  Dataset

The project uses a news article about **ACME Inc. and the Apple Pie Master**, an AI-powered automated baking machine.

The article covers:
- AI and automation in baking
- Smart kitchen technology
- Environmental sustainability
- Market impact of automated food production

---

##  How to Run

```bash
python pythonAssessment.py
````

---

## 🧪 Example Output

```
Enter a word to search for: apple

----- NEWS ARTICLE ANALYSIS -----
Occurrences: 5
Most common word: the
Average word length: 5.21
Paragraphs: 5
Sentences: 18
```

---

##  Technologies Used

* Python 3
* Regular Expressions (re module)
* Collections (Counter)
* String processing

---

##  Project Structure

```
pythonAssessment.py
README.md
```

---

## Learning Outcomes

* Text processing using Python
* Word frequency analysis
* Use of loops and conditionals
* Regular expressions for NLP tasks
* Writing modular functions

---

## Author

Brian Edward Ngoyoni
