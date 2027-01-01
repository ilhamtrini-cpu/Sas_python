def factorielle(valeur):
    counter= 1
    for i in range(1, valeur+1):
        
        counter = i * counter
    

    return counter
print(factorielle(5))





def est_carre_parfait(valeur):
    a = 0
    while True:
        if a * a == valeur:
            return True
          
        elif a == valeur :
            return False
           
        a = a + 1
print(est_carre_parfait(0))   
print(est_carre_parfait(50)) 