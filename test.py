import random
try :
    n=random.randint(1,10)
    t=0
    while True:

        nombre=int(input("entrer un nombre :"))
        t=t+1
        if nombre <1 or nombre>10:
            print("le nombre doit etre entre 1 et 10 !!")
            continue
        if n==nombre:
            print("bravo!!!")
            break
        elif nombre<n:
            print("c'est plus grand")
        elif nombre>n:
            print("c'est plus petit ")
except Exception as e:
    print("Erreur !!")
print("tes tentatives :",t)

