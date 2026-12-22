user = input("What is the Answer to the Great Question of Life, the Universe, and Everything? ").lower().replace("-"," ").strip()

if user == "42" or user == "forty two":
    print("Yes")
else:
    print("No")
