def substring(s):
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            print(s[i:j])

input_string = input("Enter a string: ")
substring(input_string)