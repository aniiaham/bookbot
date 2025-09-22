from stats import get_num_words, number_of_each_character , sorted_list
import sys


def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents


def main():
    input = sys.argv[1]
    text = get_book_text(input)
    num_words = get_num_words(text)
    letter_count = number_of_each_character(text)

    print("============ BOOKBOT ============")
    print(f"\n Analyzing book found at {input}")
    print("----------- Word Count ----------")
    print(f"'Found {num_words} total words'")
    print("----------- Character Count ----------")
    char_list = sorted_list(letter_count)
    for item in char_list:
        print(f"{item['char']}: {item['num']}")
    print("--- End report ---")
    
if len(sys.argv) < 2 or len(sys.argv) > 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
else: 
        main()




