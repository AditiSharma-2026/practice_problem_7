def count_case(string):
    upper = 0
    lower = 0

    for ch in string:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1

    print("No. of Upper case characters:", upper)
    print("No. of Lower case characters:", lower)


count_case("The quick Brow Fox")