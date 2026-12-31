note = int(input("note: "))
if 0 <= note <= 20:
    if note >= 16:
        print("Très bien")
    elif note >= 14:
        print("Bien")
    elif note >= 12:
        print("Assez bien")
    elif note >= 10:
        print("Passable")
    elif note < 10:
        print("Non admis")

else:
    print("Note invalide")
