def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if s[0:2].isalpha() and s.isalnum() and s.rstrip("0123456789").isalpha() and 2 <= len(s) <= 6:
        letters = s.rstrip("0123456789")
        numbers = s[len(letters):]
        if numbers.startswith("0"):
            return False
        else:
            return True
    else:
        return False


main()
