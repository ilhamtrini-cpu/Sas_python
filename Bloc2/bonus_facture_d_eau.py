volume = int(input("volume:"))
compteur = 0
if volume >= 6:
    volume -= 6
    compteur = 6*2
    if volume == 0:
        print(compteur)
    volume -=  14
    compteur = compteur + 14*5
    compteur = compteur + volume  * 8 
    
else:
    print("erreur")
