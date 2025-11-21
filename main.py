from stats import get_num_words, char_count, sort_char_dictionary
import sys

def get_book_text(book_path):
    with open(book_path, 'r', encoding='utf-8') as file:
        return file.read()
    
def main():

    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    
    book_text = get_book_text(book_path)
    count = get_num_words(book_text)

    print("----------- Word Count ----------")
    print(f"Found {count} total words")

    print("--------- Character Count -------")
    char_count_dict = char_count(book_text)
    sorted_list_of_dictionaries = sort_char_dictionary(char_count_dict)

    for dictionary in sorted_list_of_dictionaries:
        if dictionary["char"].isalpha():
            print(f"{dictionary["char"]}: {dictionary["num"]}")

    print("============= END ===============")


main()