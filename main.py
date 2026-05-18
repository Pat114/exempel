balance = int( input("Enter your balance: ") )
result = balance > 0
print( "Do I have money in my account? " + str(result) )


if balance > 0:
    print("Det finns pengar")

#if balance >= 1 and balance <= 10:
if 1 <= balance <= 10:
    print("Mellan 1 och 10")

elif balance > 10:
    print("Du är rik")

else:
    print("Du är fattig")
