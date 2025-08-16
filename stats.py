def count_words(text):
    words = text.split()
    return len(words)

def count_chars(text):
    charcount = {}
    for char in text:
        if char.isalpha():
            charcount[char.lower()] = charcount.get(char.lower(), 0) + 1
    return charcount

def sort_char_frequency(char_frequency):
    return dict(sorted(char_frequency.items(), key=lambda item: item[1], reverse=True))