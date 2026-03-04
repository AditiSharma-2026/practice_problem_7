def check_range(num, start, end):
    if num in range(start, end+1):
        print("Number is in range")
    else:
        print("Number is not in range")

check_range(5, 1, 10)