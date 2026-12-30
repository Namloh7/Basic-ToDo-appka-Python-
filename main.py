from ukol import Task
from datetime import datetime, date
import json
try:
    with open("ukoly.json", "r", encoding="utf-8") as file:
        ukoly = [Task(d["task"], date.fromisoformat(d["due"])) for d in json.load(file)]
except FileNotFoundError:
    with open("ukoly.json", "x", encoding="utf-8") as file:
        ukoly = []

def kontrola_inputu(min, max, text):
    while True:
        try:
            num = int(input(text))
            if min <= num <= max:
                return num
        except ValueError:
            pass
        print("Špatný input zkus to znova!")



def aktualizuj_txt():
    data = [{"task": u.task, "due": u.due.isoformat()} for u in ukoly]
    with open("ukoly.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

def pridej_ukol():
    ukol = input("Přidej další úkol: ")
    while True:
        try:
            due = datetime.strptime(input("Zadej do kdy má být úkol hotov ve formátu DD.MM.YYYY : "), "%d.%m.%Y").date()
            break
        except ValueError:
            print("Zadej datum ve správném formátu např. 26.6.2027")
    novy_ukol = Task(ukol,due)
    ukoly.append(novy_ukol)
    aktualizuj_txt()



def vypis_ukoly():
    i = 1
    for ukol in ukoly:
        print(i, " ", ukol.task,"má být hotov do: ", ukol.due)
        i += 1

def odeber_ukol():
    if not ukoly:
        print("Nemáš žádné úkoly.")
        return
    vypis_ukoly()
    ukoly.pop(kontrola_inputu(1, len(ukoly),"Napiš číslo úkoly který jsi už splnil: ") - 1)
    aktualizuj_txt()

while True:

    akce = kontrola_inputu(1,4,"Napiš 1 pro vypsání úkolů, 2 pro přidání úkolu, 3 pro odebrání úkolu: ")

    match akce:
        case 1:
            vypis_ukoly()
        case 2:
            pridej_ukol()
        case 3:
            odeber_ukol()
        case 4:
            break