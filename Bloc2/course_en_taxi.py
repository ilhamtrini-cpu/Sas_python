prix = int(input("prix: "))
heure = int(input("heure: "))
if heure >= 6 and  heure < 20 and prix >= 0:
  print(f"prix: {prix:.2f} DH")
elif heure <= 6 and heure >= 1:
  print(f"{prix * 1.5:.2f} DH")
elif heure >=20  and heure <= 23:
  print(f"{prix * 1.5:.2f} DH")
else:
   print("erreur")

