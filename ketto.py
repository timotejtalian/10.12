import random
def generate(n:int) -> list:
    zoz = []
    for i in range(n):
            zoz.append(random.randrange(5,101))
    print(zoz)
    return zoz
jojo = generate(10)
print(jojo)

for prvok in jojo:
        print(prvok)

for i in range(len(jojo)):
        print(jojo[i])

for i, prvok in enumerate(jojo):
        print(i, prvok)
    
def sucet_parne(z:list) -> int:
    sucet = 0
    for i in range(len(z)):
        if z[i] % 2 == 0:
            sucet += z[i]

    return sucet


def coho_je_viac(z:list) -> str:
    parne = 0
    neparne = 0
    for i in range (len(z)):
          if z[i] % 2 == 0:
              parne += 1
          else:
              neparne += 1
            
    if parne > neparne:
          return "parnych je viac" 
    elif neparne > parne:
            return "neparnych je viac"
    else:
            return "je ich rovnako" 

def parne_pozicie(z:list) -> list:
    parne = []
    for i in range(len(z)):
        if i % 2 == 0:
            parne.append(i)
    return parne
print(parne_pozicie(jojo))

def nie_cisla(z:list) -> list:
    niecisla = []
    for i in range(len(z)):
        if not (type (z[i]) == int or type (z[i]) == float): 
            niecisla.append(z[i])
    return niecisla
print(nie_cisla(("kuk", 5, "ahoj", -1, 2.5, 4, None, 7, [2,-12], 8, "servus",11)))


def spolu_do_retazca(z:list) -> str:
    retazec = ""                
    for i in range(len(z)):
        retazec += str(z[i])
    return retazec
print(spolu_do_retazca(jojo))
