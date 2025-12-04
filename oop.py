from Diak import Diak

def sorokba() -> list[str]:
    f = open("szoveg.txt", "r", encoding="utf8")
    f.readline()
    sorok = f.readlines()
    f.close()
    return sorok

def objektum_listaba(sorok: list[str]) -> list[Diak]:
    diakok = []
    for i in range(len(sorok)):
        adatok = sorok[i].strip().split("/")
        diak = Diak(adatok[0],adatok[1],adatok[2])
        diakok.append(diak)
    return diak

def lista_kiiras(diakok: list[Diak]):
    for i in range(len(diakok)):
        print(diakok[i])

def atlag(diakok: list[Diak]):
    osszes=0
    hossz = len(diakok)
    for i in range(hossz):
        osszes+= diakok[i].atlag
    return osszes/hossz

def teljes():
    sorok = sorokba()
    diakok = objektum_listaba(sorok)
    lista_kiiras(diakok)
    print(len(diakok))
    atlag(f"A suliatlag: {atlag(diakok):.2f}")
    