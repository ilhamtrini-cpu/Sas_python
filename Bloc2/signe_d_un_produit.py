a = int(input("a:"))
b = int(input("b: "))
if (a>0 and b>0) or (a<0 and b<0 ):
    print("Produit positif")
elif (a<0 and b>0)or (a>0 and b<0):
    print("Produit négatif")
else:
    print("Produit nul")