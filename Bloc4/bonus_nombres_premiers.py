def est_premier(n):
    if n % 2 ==0:
        return False
    elif n==1 or n==2 or n==3:
        return True
    carre =int(n ** 0.5) 
    for i in range(3,carre+1, 2):
        if n % i == 0:
            return False
        
    return True
print(est_premier(97))

####
def compter_premiers(n):
    counter = 0
    for i in range (1, n):
        if est_premier(i):
            counter = counter + 1
        else:
            continue

    return counter
print(compter_premiers(200))


