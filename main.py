from stats import get_num_words, get_char_occurences, get_list_of_char_occurences
import sys

def get_book_text(path):
    with open(path) as f:
        file_contents = f.read()
        return file_contents

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    book = get_book_text(book_path)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}")

    print("----------- Word Count ----------")
    num_words = get_num_words(book)
    print(f"Found {num_words} total words")

    print("--------- Character Count -------")
    occurences = get_char_occurences(book)
    occurences_list = get_list_of_char_occurences(occurences)

    for item in occurences_list:
        print(f"{item['char']}: {item['num']}")

    print("============= END ===============")

main()
