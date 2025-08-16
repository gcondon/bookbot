import sys
from stats import count_words, count_chars, sort_char_frequency

def get_book_text(book_path):
    with open(book_path, 'r') as book_file:
        return book_file.read()


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book = sys.argv[1]
    book_text = get_book_text(book)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book}...")
    print("----------- Word Count ----------")
    num_words = count_words(book_text)
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    char_frequency = count_chars(book_text)
    for char, count in sort_char_frequency(char_frequency).items():
        print(f"{char}: {count}")
    print("============ END ===============")

main()