#na vstupe je retazec z ang abecedy
#napiste funkciu kde tento retazec bude ako vstupny parameter a funkcia vrati retazec kde male pismena budu vymenene za velke a naopak o ostatne znaky ostanu nezmenene

retazec = "Hello World!"
def zamena_pismen(retazec):
    vysledok = ""
    for znak in retazec:
        if znak.islower():
            vysledok += znak.upper()
        elif znak.isupper():
            vysledok += znak.lower()
        else:
            vysledok += znak
    return vysledok
print(zamena_pismen(retazec))