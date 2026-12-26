text = input("camelCase: ")

result = ""
for letter in text:
    if letter.isupper():
        result += "_" + letter.lower()
    else:
        result += letter

print("snake_case:",result)
