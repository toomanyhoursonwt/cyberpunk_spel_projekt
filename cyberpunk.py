import random as rand
import math
import funktioner
import listor_namn
import time

STEG_FALLA = 1
STEG_FIENDE = 2
STEG_KISTA = 3

print("""
 /$$$$$$$$                  /$$                          
|__  $$__/                 | $$                          
   | $$  /$$$$$$   /$$$$$$$| $$$$$$$  /$$$$$$$   /$$$$$$ 
   | $$ /$$__  $$ /$$_____/| $$__  $$| $$__  $$ /$$__  $$
   | $$| $$$$$$$$| $$      | $$  \ $$| $$  \ $$| $$  \ $$
   | $$| $$_____/| $$      | $$  | $$| $$  | $$| $$  | $$
   | $$|  $$$$$$$|  $$$$$$$| $$  | $$| $$  | $$|  $$$$$$/
   |__/ \_______/ \_______/|__/  |__/|__/  |__/ \______/ 
                                                         
                                                         
                                                         
 /$$$$$$$            /$$ /$$                             
| $$__  $$          | $$|__/                             
| $$  \ $$  /$$$$$$ | $$ /$$ /$$$$$$$   /$$$$$$          
| $$  | $$ /$$__  $$| $$| $$| $$__  $$ /$$__  $$         
| $$  | $$| $$$$$$$$| $$| $$| $$  \ $$| $$  \ $$         
| $$  | $$| $$_____/| $$| $$| $$  | $$| $$  | $$         
| $$$$$$$/|  $$$$$$$| $$| $$| $$  | $$|  $$$$$$$         
|_______/  \_______/|__/|__/|__/  |__/ \____  $$         
                                            | $$         
                                            | $$         
                                            |__/         
""")
print("----------------------")

funktioner.print_slow("Vad är din karaktärs namn? ")
namn_karaktar = input("")
karaktar_stats = {
    "kraft":10, #direkt påverkan på dmg
    "hälsa":10, #direkt påverkan på, start 100 hp
    "medvetenhet":10, #chans att börja turn först
    "försvar":5, #block chans 20% max 80%
}

class Entity: 
    def __init__(self, namn, kraft, hälsa, försvar):
        self.namn = namn
        self.kraft = kraft
        self.hälsa = hälsa
        self.försvar = försvar

class Item:
    def __init__(self, namn, kraft, försvar, hälsa, medvetenhet):
        self.namn = namn
        self.kraft = kraft
        self.försvar = försvar
        self.hälsa = hälsa
        self.medvetenhet = medvetenhet

uppgradering = 0
poang = 5
while poang > 0:
    funktioner.print_slow(f"Du har {poang} poäng att dela ut till dina stats.")
    funktioner.print_slow(f"Dina stats är {karaktar_stats}")
    try:
        funktioner.print_slow("Tryck [1] för att öka kraft    Tryck [2] för att öka hälsa    Tryck [3] för att öka medvetenhet   Tryck [4] för att öka försvar  ")
        uppgradering = int(input(""))
    except:
        funktioner.print_slow("Skriv ett tal 1-4")
        poang = poang + 1
    if uppgradering == 1:
        karaktar_stats["kraft"] += 1
    elif uppgradering == 2:
        karaktar_stats["hälsa"] += 1
    elif uppgradering == 3:
        karaktar_stats["medvetenhet"] += 1
    elif uppgradering == 4:
        karaktar_stats["försvar"] += 1
    poang = poang - 1

funktioner.print_slow(f"Dina stats är {karaktar_stats}")
playerhp = funktioner.halsa(karaktar_stats["hälsa"])
dead = False

aventyr = 0
while aventyr < 10:
    funktioner.print_slow("Välj att fortsätta på din resa vänster[v] eller höger[h]")
    val = input("")
    if val == "v" or val == "V":
        funktioner.print_slow("Du gick vänster...")
    elif val == "h" or val == "H":
        funktioner.print_slow("Du gick höger...")
    else:
        funktioner.print_slow("Skriv v eller h")
        continue
    steg = funktioner.steg()
    if steg == STEG_FALLA:
        if funktioner.parera(karaktar_stats["försvar"]) == False:
            falla = funktioner.skada(rand.randint(5, 15), playerhp)
            falla_hp_skillnad = playerhp - falla
            playerhp = falla
            if playerhp <= 0:
                dead = True
            else:
                funktioner.print_slow(f"Du tog {falla_hp_skillnad} skada från en fälla men överlevde med {playerhp}")
        else:
            funktioner.print_slow("Du stötte på en fälla men lyckades ta dig undan")
    elif steg == STEG_FIENDE:
        startattack = funktioner.start_attack(karaktar_stats["medvetenhet"])
        fiende = Entity(listor_namn.enemy_name[rand.randrange(len(listor_namn.enemy_name))], rand.randint(5, 10), 
                        funktioner.halsa(rand.randint(aventyr+2, 12)), 5)
        funktioner.print_slow(f"Du stötte på fienden {fiende.namn} med {fiende.hälsa} hp")
        if startattack == True:
            funktioner.print_slow("Du börjar striden!")
            while True:
                if funktioner.parera(fiende.försvar) == False:
                    hp_skillnad = fiende.hälsa
                    fiende.hälsa = funktioner.skada(karaktar_stats["kraft"], fiende.hälsa)
                    hp_skillnad = hp_skillnad - fiende.hälsa
                    if fiende.hälsa < 0:
                        fiende.hälsa = 0
                    funktioner.print_slow(f"Fienden tog {hp_skillnad} skada och har nu {fiende.hälsa} hp kvar")
                    if fiende.hälsa == 0:
                        funktioner.print_slow(f"Du besegrade {fiende.namn}!")
                        break
                else:
                    funktioner.print_slow(f"{fiende.namn} lyckades blockera attacken utan att ta skada")
                #FÖR SPELARE:
                if funktioner.parera(karaktar_stats["försvar"]) == False:
                    hp_skillnad2 = playerhp
                    playerhp = funktioner.skada(fiende.kraft, playerhp)
                    hp_skillnad2 = hp_skillnad2 - playerhp
                    if playerhp < 0:
                        playerhp = 0
                    funktioner.print_slow(f"Du tog {hp_skillnad2} skada och har nu {playerhp} hp kvar")
                    if playerhp == 0:
                        dead = True
                        break
                else:
                    funktioner.print_slow("Du lyckades blockera attacken utan att ta skada")
                print("")
        elif startattack == False:
            funktioner.print_slow("Fienden börjar striden!")
            while True:
                if funktioner.parera(karaktar_stats["försvar"]) == False:
                    hp_skillnad2 = playerhp
                    playerhp = funktioner.skada(fiende.kraft, playerhp)
                    hp_skillnad2 = hp_skillnad2 - playerhp
                    if playerhp < 0:
                        playerhp = 0
                    funktioner.print_slow(f"Du tog {hp_skillnad2} skada och har nu {playerhp} hp kvar")
                    if playerhp == 0:
                        dead = True
                        break
                else:
                    funktioner.print_slow("Du lyckades blockera attacken utan att ta skada")
                #FÖR FIENDER
                if funktioner.parera(fiende.försvar) == False:
                    hp_skillnad = fiende.hälsa
                    fiende.hälsa = funktioner.skada(karaktar_stats["kraft"], fiende.hälsa)
                    hp_skillnad = hp_skillnad - fiende.hälsa
                    if fiende.hälsa < 0:
                        fiende.hälsa = 0
                    funktioner.print_slow(f"Fienden tog {hp_skillnad} skada och har nu {fiende.hälsa} hp kvar")
                    if fiende.hälsa == 0:
                        funktioner.print_slow(f"Du besegrade {fiende.namn}!")
                        break
                else:
                    funktioner.print_slow(f"{fiende.namn} lyckades blockera attacken utan att ta skada")                
                print("")            
    if steg == STEG_KISTA:
        item = Item(listor_namn.item_name[rand.randrange(len(listor_namn.item_name))], rand.randint(0, 3), rand.randint(0,3), rand.randint(0,3), rand.randint(0,3))
        listor_namn.item_name.remove(item.namn)
        karaktar_stats["kraft"] += item.kraft
        karaktar_stats["försvar"] += item.försvar
        karaktar_stats["hälsa"] += item.hälsa
        karaktar_stats["medvetenhet"] += item.medvetenhet
        funktioner.print_slow(f"Du fick föremålet {item.namn} som ökade dina stats med [{item.kraft}] kraft, [{item.hälsa}] hälsa,  [{item.medvetenhet}] medvetenhet, [{item.försvar}] försvar")
        print(karaktar_stats)
    if dead == True:
        funktioner.print_slow("Du dog... GAME OVER")
        break
    hp = funktioner.halsa(karaktar_stats["hälsa"])
    hp = hp - playerhp
    hpheal_skillnad =  rand.randint(0, hp)
    playerhp = playerhp + hpheal_skillnad
    funktioner.print_slow(f"Du healade med {hpheal_skillnad} och har nu {playerhp} kvar")
    aventyr = aventyr + 1
# bossfight
if dead == False:
    print("")
    boss = Entity(listor_namn.boss_name[rand.randrange(len(listor_namn.boss_name))], rand.randint(14, 16), 
                    funktioner.halsa(rand.randint(20, 40)), 12)
    funktioner.print_slow(f"Du stötte på bossen {boss.namn} med {boss.hälsa} hp")
    while True:
        if funktioner.parera(karaktar_stats["försvar"]) == False:
            hp_skillnad3 = playerhp
            playerhp = funktioner.skada(boss.kraft, playerhp)
            hp_skillnad3 = hp_skillnad3 - playerhp
            if playerhp < 0:
                playerhp = 0
            funktioner.print_slow(f"Du tog {hp_skillnad3} skada och har nu {playerhp} hp kvar")
            if playerhp == 0:
                dead = True
                break
        else:
            funktioner.print_slow("Du lyckades blockera attacken utan att ta skada")
        if funktioner.parera(boss.försvar) == False:
            hp_skillnad4 = boss.hälsa
            boss.hälsa = funktioner.skada(karaktar_stats["kraft"], boss.hälsa)
            hp_skillnad4 = hp_skillnad4 - boss.hälsa
            if boss.hälsa < 0:
                boss.hälsa = 0
            funktioner.print_slow(f"Fienden tog {hp_skillnad4} skada och har nu {boss.hälsa} hp kvar")
            if boss.hälsa == 0:
                funktioner.print_slow(f"Du besegrade {boss.namn}!")
                break
        else:
            funktioner.print_slow(f"{boss.namn} lyckades blockera attacken utan att ta skada")
        print("")