def main():
    time = input("Time: ").lower()
    hours = convert(time)

    if 7 <= hours <= 8:
        print("breakfast time")
    elif 12 <= hours <= 13:
        print("lunch time")
    elif 18 <= hours <= 19:
        print("dinner time")


def convert(time):
    if " " in time:
        clock, suffix = time.split(" ")
    else:
        clock, suffix = time, ""

    hours, minutes = clock.split(":")
    hours = int(hours)

    if suffix == "p.m." and hours != 12:
        hours += 12
    elif suffix == "a.m." and hours == 12:
        hours = 0

    return hours + int(minutes) / 60

if __name__ == "__main__":
    main()
