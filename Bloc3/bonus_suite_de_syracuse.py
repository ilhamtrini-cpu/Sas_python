etape = 0
max = 0
number = int(input("entre un nombre : "))
while True:
    if number == 1 :
        break
    if number % 2 == 0:
        number = number / 2
    else:
        number = (number * 3) + 1
    if number > max :
        max = number
    etape +=1
print(etape ,max)