def count_words(filepath):
    num_words = len(filepath.split())
    print(f"Found {num_words} total words")

def count_chars(filepath):
    text = filepath
    char_counts = {}

    for char in text.lower():
        if char in char_counts:
            char_counts[char] += 1
        else:
            char_counts[char] = 1

    return char_counts

def sort_chars(char_counts):
    chars_list = []
    for char, count in char_counts.items():
        chars_list.append({"char": char, "num": count})
    def sort_on(item):
        return item["num"]

    chars_list.sort(key=sort_on, reverse=True)
    return chars_list