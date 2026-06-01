# pythonAssessment.py

import re
from collections import Counter



# FUNCTIONS 

def count_specific_word(text, search_word):
    if not text or not search_word:
        return 0

    words = re.findall(r'\b\w+\b', text.lower())
    return words.count(search_word.lower())


def identify_most_common_word(text):
    if not text.strip():
        return None

    words = re.findall(r'\b\w+\b', text.lower())

    if not words:
        return None

    counts = Counter(words)
    return counts.most_common(1)[0][0]


def calculate_average_word_length(text):
    if not text.strip():
        return 0

    words = re.findall(r'\b\w+\b', text)

    if not words:
        return 0

    total = 0
    for w in words:
        total += len(w)

    return total / len(words)


def count_paragraphs(text):
    if not text.strip():
        return 1

    paragraphs = [p for p in text.split("\n\n") if p.strip()]
    return len(paragraphs)


def count_sentences(text):
    if not text.strip():
        return 1

    return len(re.findall(r'[.!?]', text))



# NEWS ARTICLE


news_article = """
ACME Inc. Unveils Revolutionary Apple Pie Machine, Transforming Baking with Automation

ACME Inc., a leading innovator in culinary technology, has launched a groundbreaking new device that promises to revolutionize the way apple pies are made. Dubbed the “Apple Pie Master,” this machine combines cutting-edge technology with traditional baking techniques to automate the entire pie-making process, ensuring perfect pies every time.

At a press conference held at ACME Inc.'s headquarters in Springfield, the company's CEO, Jane Doe, introduced the Apple Pie Master to an eager audience of journalists, culinary experts, and industry insiders. "Our goal has always been to make cooking and baking accessible and enjoyable for everyone, and with the Apple Pie Master, we are making a giant leap forward," Doe stated.

The Apple Pie Master is designed to simplify the baking process while maintaining the quality and taste of a homemade pie. The machine is equipped with AI-driven sensors that can analyze the quality of ingredients, adjust cooking times, and even replicate intricate baking techniques perfected by master chefs. “This isn't just about saving time; it's about enhancing the baking experience and ensuring consistent results,” Doe explained.
"""



# MAIN PROGRAM 

def run_program():
    search_word = ""

    while search_word.strip() == "":
        search_word = input("Enter a word to search for: ")

        if search_word.strip() == "":
            print("Please enter a valid word.")
        else:
            print("Analyzing article...")

    print("\n----- NEWS ARTICLE ANALYSIS -----")
    print("Occurrences:", count_specific_word(news_article, search_word))
    print("Most common word:", identify_most_common_word(news_article))
    print("Average word length:", round(calculate_average_word_length(news_article), 2))
    print("Paragraphs:", count_paragraphs(news_article))
    print("Sentences:", count_sentences(news_article))



if __name__ == "__main__":
    run_program()