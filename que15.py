def sort_words(sequence):
    words = sequence.split("-")
    words.sort()
    return "-".join(words)

print(sort_words("green-red-yellow-black-white"))
# Output: black-green-red-white-yellow