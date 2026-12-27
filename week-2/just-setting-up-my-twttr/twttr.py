text = input("Input: ")

result = ""
for letter in text:
    if letter.lower() not in "aeiou":
        result += letter

print("Output:", result)
