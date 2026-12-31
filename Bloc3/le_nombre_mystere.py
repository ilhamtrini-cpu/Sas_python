i = 0
while(True):
    i+=1
    nombre= int(input("entre ton nombre: "))
    if nombre < 37:
       print("Trop petit")  
    elif nombre > 37:
       print("Trop grand")
    else:
       print(f"Bravo, trouvé en {i} essais")
       break