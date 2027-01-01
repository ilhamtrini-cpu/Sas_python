h= int(input("entre hauteur: "))
etoile = 1
espace = h - 1
for i in range(1, h+1):
    print(f"{" "* espace} {"*" * etoile} {" "* espace}")
    etoile +=2
    espace =espace -1