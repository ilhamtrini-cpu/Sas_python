Duree = int(input("Durée en secondes: "))
heure = Duree// 3600
reste = Duree % 3600
minute = reste// 60
seconde = reste % 60
print(f"{heure} h {minute} min {seconde} s")