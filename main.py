import sys
from stats import count_words, count_chars, sort_chars

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    return sys.argv[1]

path = main()
filepath = get_book_text(path)

print("============ BOOKBOT ============")
print(f"Analyzing book found at {path}...")
print("----------- Word Count ----------")
count_words(filepath)
print("--------- Character Count -------")
sorted = sort_chars(count_chars(filepath))
for item in sorted:
    if item["char"].isalpha():
        print(f"{item['char']}: {item['num']}")

print("============== END ==============")