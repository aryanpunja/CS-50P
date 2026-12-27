owed = 50
while owed > 0:
    coin = int(input("Insert Coin: "))
    if coin in [25,10,5]:
        owed -= coin
        if owed > 0:
            print("Amount Due:",owed)
    else:
        print("Amount Due:",owed)

if owed <= 0:
    print("Change owed:",-1*owed)
