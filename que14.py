def is_pangram(sentence):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    sentence = sentence.lower()

    for letter in alphabet:
        if letter not in sentence:
            return False
    return True


print(is_pangram("The quick brown fox jumps over the lazy dog"))