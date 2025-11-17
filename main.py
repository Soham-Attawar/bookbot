import sys
from stats import no_of_words
from stats import character_count
from stats import sorted_character_count

def get_book_text(filepath):
    with open(filepath) as file:
        return file.read()

def main():
    if(sys.argv.__len__() != 2):
        print("Usage: python3 main.py <path_to_book>")
        return sys.exit(1)
    else:
        book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    num_words = no_of_words(book_text)
    chars = character_count(book_text)
    
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    sorted_list = sorted_character_count(book_text)
    for item in sorted_list:
        ch = item["char"]
        if not ch.isalpha():
            continue
        print(f"{ch}: {item['num']}")
    print("============= END ===============")

if __name__ == "__main__":
    main()