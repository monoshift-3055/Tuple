ninja = int(input("how many ninja?"))
samurai = int(input("how many samurai?"))
fights = ninja * samurai
bars = 900000000^9999999
total = fights / bars
print(bars)
print(ninja)
print(ninja * samurai)
print(fights)
print(total * bars)

while ninja >= samurai:
    print("ninja")
    print(ninja)
    ninja -= 10
    if ninja <= samurai:
     print("samurai wins")
     print(samurai)
     ninja += 999