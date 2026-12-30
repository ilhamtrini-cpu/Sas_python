Article = input("Article: ")
Prix = float(input("Prix: "))
Quentité = int(input("Quentité: "))
Remise = float(input("Remise: "))

Total = Prix * Quentité
Remise = Total * Remise / 100
Payer = Total - Remise 

print(f"{Quentité} x {Article}")
print(f"Total : {Total:.2f}dh")
print(f"Remise :{Remise:.2f}dh")
print(f"Payer :.{Payer:.2f}dh")