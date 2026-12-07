import random as rand
import funktioner
import listor_namn
import time

STEG_FALLA = 1
STEG_FIENDE = 2
STEG_KISTA = 3

funktioner.print_slow(r"""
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
time.sleep(1)
print("----------------------")

funktioner.print_slow("Året är 7720 och ruinerna som en gång kallades USA styrs av megacorps och deras intressen...\nDu är en ensam nomad med ett mål...\n\nTa dig till Bright City, oavsett vad som krävs.")
funktioner.print_slow("Vad är din karaktärs namn? ")
namn_karaktar = input("")
karaktar_stats = {
    "kraft":10, #direkt påverkan på dmg
    "halsa":10, #direkt påverkan på, start 100 hp
    "medvetenhet":10, #chans att börja turn först
    "forsvar":5, #block chans 20% max 80%
}

class Entity: 
    def __init__(self, namn, kraft, halsa, forsvar):
        self.namn = namn
        self.kraft = kraft
        self.halsa = halsa
        self.forsvar = forsvar

class Item:
    def __init__(self, namn, kraft, forsvar, halsa, medvetenhet):
        self.namn = namn
        self.kraft = kraft
        self.forsvar = forsvar
        self.halsa = halsa
        self.medvetenhet = medvetenhet

uppgradering = 0
poang = 5
while poang > 0:
    funktioner.print_slow(f"Du har {poang} poäng att dela ut till dina stats.")
    funktioner.print_slow(f"Dina stats är {karaktar_stats["kraft"]} kraft, {karaktar_stats["halsa"]} hälsa, {karaktar_stats["medvetenhet"]} medvetenhet, {karaktar_stats["forsvar"]} försvar ")
    try:
        funktioner.print_slow("Tryck [1] för att öka kraft    Tryck [2] för att öka hälsa    Tryck [3] för att öka medvetenhet   Tryck [4] för att öka försvar  ")
        uppgradering = int(input(""))
    except:
        funktioner.print_slow("Skriv ett tal 1-4")
        poang = poang + 1
    if uppgradering == 1:
        karaktar_stats["kraft"] += 1
    elif uppgradering == 2:
        karaktar_stats["halsa"] += 1
    elif uppgradering == 3:
        karaktar_stats["medvetenhet"] += 1
    elif uppgradering == 4:
        karaktar_stats["forsvar"] += 1
    poang = poang - 1
funktioner.print_slow(f"Dina stats är {karaktar_stats["kraft"]} kraft, {karaktar_stats["halsa"]} hälsa, {karaktar_stats["medvetenhet"]} medvetenhet, {karaktar_stats["forsvar"]} försvar ")

playerhp = funktioner.halsa(karaktar_stats["halsa"])
dead = False
xp = 0
fiendenummer = 0
lvlup = 0
inventory = []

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
        if funktioner.parera(karaktar_stats["forsvar"]) == False:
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
        listor_namn.enemy_name.remove(fiende.namn)
        funktioner.print_slow(f"Du stötte på fienden {fiende.namn} med {fiende.halsa} hp")
        if startattack == True:
            funktioner.print_slow("Du börjar striden!")
            while True:
                if funktioner.parera(fiende.forsvar) == False:
                    hp_skillnad = fiende.halsa
                    fiende.halsa = funktioner.skada(karaktar_stats["kraft"], fiende.halsa)
                    hp_skillnad = hp_skillnad - fiende.halsa
                    if fiende.halsa < 0:
                        fiende.halsa = 0
                    funktioner.print_slow(f"Fienden tog {hp_skillnad} skada och har nu {fiende.halsa} hp kvar")
                    if fiende.halsa == 0:
                        funktioner.print_slow(f"Du besegrade {fiende.namn}!")
                        fiendenummer = fiendenummer + 1
                        xp = funktioner.exp(xp)
                        lvl = funktioner.level(xp, fiendenummer)
                        if lvl == True:
                            funktioner.print_slow("Du gick upp i level och kan lägga till ett poäng till dina stats")
                            while True:    
                                try:
                                    funktioner.print_slow("Tryck [1] för att öka kraft    Tryck [2] för att öka hälsa    Tryck [3] för att öka medvetenhet   Tryck [4] för att öka försvar  ")
                                    lvlup = int(input(""))
                                except:
                                    funktioner.print_slow("Skriv ett tal 1-4")
                                if lvlup == 1:
                                    karaktar_stats["kraft"] += 1
                                elif lvlup == 2:
                                    karaktar_stats["halsa"] += 1
                                elif lvlup == 3:
                                    karaktar_stats["medvetenhet"] += 1
                                elif lvlup == 4:
                                    karaktar_stats["forsvar"] += 1
                                if karaktar_stats["forsvar"] > 20:
                                    karaktar_stats = 20
                                    funktioner.print_slow("Du har nått max försvar")
                                    continue
                                funktioner.print_slow(f"Dina stats är {karaktar_stats["kraft"]} kraft, {karaktar_stats["halsa"]} hälsa, {karaktar_stats["medvetenhet"]} medvetenhet, {karaktar_stats["forsvar"]} försvar")
                                xp = 0
                                break                            
                        break
                else:
                    funktioner.print_slow(f"{fiende.namn} lyckades blockera attacken utan att ta skada")
                #FÖR SPELARE:
                if funktioner.parera(karaktar_stats["forsvar"]) == False:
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
                if funktioner.parera(karaktar_stats["forsvar"]) == False:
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
                if funktioner.parera(fiende.forsvar) == False:
                    hp_skillnad = fiende.halsa
                    fiende.halsa = funktioner.skada(karaktar_stats["kraft"], fiende.halsa)
                    hp_skillnad = hp_skillnad - fiende.halsa
                    if fiende.halsa < 0:
                        fiende.halsa = 0
                    funktioner.print_slow(f"Fienden tog {hp_skillnad} skada och har nu {fiende.halsa} hp kvar")
                    if fiende.halsa == 0:
                        funktioner.print_slow(f"Du besegrade {fiende.namn}!")
                        fiendenummer = fiendenummer + 1
                        xp = funktioner.exp(xp)
                        lvl = funktioner.level(xp, fiendenummer)
                        if lvl == True:
                            funktioner.print_slow("Du gick upp i level och kan lägga till ett poäng till dina stats")
                            while True:    
                                try:
                                    funktioner.print_slow("Tryck [1] för att öka kraft    Tryck [2] för att öka hälsa    Tryck [3] för att öka medvetenhet   Tryck [4] för att öka försvar  ")
                                    lvlup = int(input(""))
                                except:
                                    funktioner.print_slow("Skriv ett tal 1-4")
                                if lvlup == 1:
                                    karaktar_stats["kraft"] += 1
                                elif lvlup == 2:
                                    karaktar_stats["halsa"] += 1
                                elif lvlup == 3:
                                    karaktar_stats["medvetenhet"] += 1
                                elif lvlup == 4:
                                    karaktar_stats["forsvar"] += 1
                                if karaktar_stats["forsvar"] > 20:
                                    karaktar_stats = 20
                                    funktioner.print_slow("Du har nått max försvar")
                                    continue
                                funktioner.print_slow(f"Dina stats är {karaktar_stats["kraft"]} kraft, {karaktar_stats["halsa"]} hälsa, {karaktar_stats["medvetenhet"]} medvetenhet, {karaktar_stats["forsvar"]} försvar")
                                xp = 0
                                break
                        break
                else:
                    funktioner.print_slow(f"{fiende.namn} lyckades blockera attacken utan att ta skada")                
                print("")            
    
    if steg == STEG_KISTA:
        item = Item(listor_namn.item_name[rand.randrange(len(listor_namn.item_name))], rand.randint(0, 3), rand.randint(0,3), rand.randint(0,3), rand.randint(0,3))
        listor_namn.item_name.remove(item.namn)
        inventory.append(item.namn)
        karaktar_stats["kraft"] += item.kraft
        karaktar_stats["forsvar"] += item.forsvar
        if karaktar_stats["forsvar"] > 20:
            karaktar_stats["forsvar"] = 20
            funktioner.print_slow("Du har nått max försvar")
        karaktar_stats["halsa"] += item.halsa
        karaktar_stats["medvetenhet"] += item.medvetenhet
        funktioner.print_slow(f"Du fick föremålet {item.namn} som ökade dina stats med [{item.kraft}] kraft, [{item.halsa}] hälsa,  [{item.medvetenhet}] medvetenhet, [{item.forsvar}] försvar")
        funktioner.print_slow(f"Dina nya stats är {karaktar_stats["kraft"]} kraft, {karaktar_stats["halsa"]} hälsa, {karaktar_stats["medvetenhet"]} medvetenhet, {karaktar_stats["forsvar"]} försvar")
    if dead == True:
        funktioner.print_slow("Du dog... GAME OVER")
        break

    hp = funktioner.halsa(karaktar_stats["halsa"])
    hp = hp - playerhp
    hpheal_skillnad =  rand.randint(0, hp)
    playerhp = playerhp + hpheal_skillnad
    se_inv = input("Vill du se ditt inventory, skriv [i]")
    if se_inv == "i" or se_inv == "I":
        print(inventory) 
    funktioner.print_slow(f"Du healade med {hpheal_skillnad} och har nu {playerhp} kvar")
    aventyr = aventyr + 1

# bossfight
if dead == False:
    funktioner.print_slow("Bright City's skyskrapor lyser på horisonten.\nDu är så nära, men ett sista hinder ligger framför dig...")
    fram = input("Tryck enter för att gå vidare ")
    print("")
    boss = Entity(listor_namn.boss_name[rand.randrange(len(listor_namn.boss_name))], rand.randint(14, 16), 
                    funktioner.halsa(rand.randint(17, 25)), 12)
    funktioner.print_slow(f"Du stötte på bossen {boss.namn} med {boss.halsa} hp!")
    while True:
        if funktioner.parera(karaktar_stats["forsvar"]) == False:
            hp_skillnad3 = playerhp
            playerhp = funktioner.skada(boss.kraft, playerhp)
            hp_skillnad3 = hp_skillnad3 - playerhp
            if playerhp < 0:
                playerhp = 0
            funktioner.print_slow(f"Du tog {hp_skillnad3} skada och har nu {playerhp} hp kvar")
            if playerhp == 0:
                funktioner.print_slow("Du dog... GAME OVER")
                break  
        else:
            funktioner.print_slow("Du lyckades blockera attacken utan att ta skada")
        if funktioner.parera(boss.forsvar) == False:
            hp_skillnad4 = boss.halsa
            boss.halsa = funktioner.skada(karaktar_stats["kraft"], boss.halsa)
            hp_skillnad4 = hp_skillnad4 - boss.halsa
            if boss.halsa < 0:
                boss.halsa = 0
            funktioner.print_slow(f"Fienden tog {hp_skillnad4} skada och har nu {boss.halsa} hp kvar")
            if boss.halsa == 0:
                funktioner.print_slow(f"Du besegrade {boss.namn}!")
                funktioner.print_slow("Det sista hindret mellan dig och Bright City har fallit...\nDet har varit en svår resa men är över och du har överlevt mestadels levande.\n\n Det enda som återstår är att gå den sista kilometern...\n\n\nTryck på W för att gå den sista kilometern:")
                while True:
                    sista_kilometern = input("")
                    if sista_kilometern == "w" or sista_kilometern == "W":
                        funktioner.print_slow("Det bländande neonljuset blir bara starkare, tills du inte kan se något mer.\nDu har anlänt i Bright City.")
                        print(r"""
████████████████████████████████████████████████████████████████████████████████████████████████████
██████▓█████████████████████████▓▓███████████████░░████████▒█████████████████████▓▓▓▓▓▓▓▓▓▓█████▓███
█████▓▓██████████████████████████████████████████░░█████████████████▓▓▓████████▓▓▓▓░   ░▒▓▓▓▓███▓▓██
███████████████▒▓███████████████████████████████▓░░▓██████████████████████████▓▓▓░        ▒▓▓▓██████
███████████████████████▓▓███████████████▓▒████▓▓░  ░▒▓████████▓███████████▓▓█▓▓▓▒          ▒▓▓██████
██████████▓▓██████████████████████████████████▓▓▓▓▓▓▓▓███████████████████████▓▓▓▒          ▒▓▓██████
██▓▒▓█████▓▓▓████████████████████▓▓████████▓▓▓▒ ▒▓▓▒░▒▓▓▓████████████████████▓▓▓▓         ░▓▓▓██████
██████████▓▓▓██████████████████████████████▓▒▓▒░▒▒▒▒ ▒▓▒▓▓████████▓▓██████████▓▓▓▓▒      ▒▓▓▓███████
████████▓▒▓▓▓▒▓█████████████▓██████████████▓░ ▒░    ░▒ ░▓▓████████▓▓███████▓███▓▓▓▓▓▓▓▓▓▓▓▓▓███▓████
████████▒    ░▓█████▓██████▓▓▓██████████▓▓▓▓▒▒        ▒▒▒▓▓▓██████▓▓▓▓█████████████▓▓▓▓▓███████▓▓███
████▓▓▒▒▒▒▓▓▓▓▓████████████▓▓▓████████▓▓▓▒░░░░░░░░░░░░░░░░░▓▓▓██▓▓▓▒▒▓▓███████████████████▓▓███▓▓▓██
███▓▓▓▒      ░▓▓▓▓███████▓▓▒▒▒▓██████▓▒▓▓▒░        ░░  ░  ▒▓▓▒▓█▓▓▒▒▒▒▓▓█████████▓▒██████▓▓▓██▓▓▓▓▓▓
▓▓▓▓▓▓▒           ░▓████▓▓▓▓▓▓▓██████▓ ▓▓▒▒          ░ ░░░▒▓▓ ▓▓▓▓▒░▒▒▓▓█████████████████▓▓▓█▓▓     
    ▓▓▒            ▓▓██▓▓▒░░░▒▓█████▓▓ ▓▓▓▓▒▒░       ░ ░▒▒▓▓▓ ▓▓▓▓▒░░▒▓▓█████▓▓▓▓▓▓▓▒▓██▓▓▓▓▓▓▓     
░░░░▒▓▒            ▓▓▓▓▓▓▒  ░▒▓███▓▓▓▓ ▒▓▓▓▓▒░ ▒  ░░▒░░▒▓▓▓▓▓ ▓▓▓▓░  ░▓▓▓▓▓▓▒▒▒▒▒▒▒▒▒▒▓█▓░  ▒▓▓░░░░░
▒▒▒▒▓▓▒            ▓▓▓▓▓▓▒░░░▒▓██▓▓▒▓▓ ▒▓ ░▓▒▒░░░░░░▒░░▒▒▒ ▒▓ ▓▓▓▓▒▒▒▒▒▒▓▓▓▓▒      ░▒▒▓█▓   ░▓▓▒▒▒▒▒
▓▓▓▓▓▓▒      ░░    ▓▓▓▓▓▓▒   ▒▓▓▓▓▓▒▓▓▓▓▓ ░▓▓▓▒ ░     ▒▓▓▓ ▒▓▓▓▓▓▓▒▒▒▒▒▒▓▓▓▓▒ ░░░░▒▒▒▒▓▓▓   ░▓▓▓▓▓▓▓
▓▒▒▓▓▓▓▒▒▒░        ▓▒▒▒▓▓▒░░░▒▓▓▓▓▓▒▓▓▓▓▓ ░▓▓▓▒░▒░░   ▒▓▓▒ ▒▓▓▓▓▓▓▒░░░▒▒▓▓▓▓        ░▒▓▓▓   ░▓▓▓▓▓▓▓
▒▒▒▒▒▒▒▒▒▒▓░░▒▒▒▒▒▒▓▒▒▒▓▓▒   ▒▓▓▓▒▒▒▒▒▓▓▓ ░▒▓▓▒▒ ░▓ ░▒▒▓▓▒ ▒▓▓▓▓▓▓▒░░░░▒▓▓▓▓▒▒▒▒▒▒▒▒▒▒▓▓▒░ ░▓▓▓▓▓▓▓▓
▓▓▓▓▓▓▒▒▒▓▓▒▒░░░░░░▓▒▒▒▓▓▒░░░▒▓▓▓░░░░▒▓▓▓ ░▓▓▒▒░ ░▒  ▒▒▓▓▒ ▒▓▓▒ ░▒░   ░▒▓▓▓▓▒░░▒ ▒ ░▒▒▓▓▒▒▒▒▒▒░▒░▒░░
   ▓░   ░▓▓▒▒▒▒▒▒▓▓▓▒▒▒▓▓▒░░░▒▓▓▓▒░░░▒▓▓▓ ░▒▓▒▒░ ░▒  ▒▒▓▓▒ ▒▓▒▒  ▓░    ▒▓▓▓▓▒▒     ▒▒▒▓▓▒░░▒▒▒▒░░░░░
▒▒▒▓▓▒▒▒▒▓▓▒▒▒▒▒▓▓▓▓▓▒▒▓▓▓▒▒▒▒▓▓▓▒▒▒▒▒▓▒▒ ░▒▓▒▒░ ░▒  ▒▒▒▓▒ ▒▒▒▓▒▓▓▒▒▓▒▒▒▒▒▓▓▒░░   ░░░▒▓▓▒  ▒▓▓▓▒▒▒▒▒
▒▒▒▓▒░▒▒▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒▒▒▒▒▒▓▓▓▓▒▒▒▓░░▒▒▓▓▒ ▒▒▓▒▒▓▓▒▒▓▒▒▒▒▒▓▓▓▒▒▒▒▒▒▒▒▓▓▓▓▒▒▓▓▒▒░    
░░▒▓▒░  ░▓▒ ░▓▓░ ░▓▓▒▒▒▓▓▒░░░▒▓▓▓▓▒▒▒▒▓▓▓░▒▓▓▓▓▓▒▒▒▒▓▓▓▓▓▓▓▓▓▓▓▓▓▒▒▒▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒▒▒▒▒▒▒▒
▓▓▓▓▓▓▓▓▓▓▓▒▓▓▓▒▒▒▓▓▒▒▒▓▓▒░░░▒▓▓▓▓▒▒▒▒▒▓▓ ░▓▓▒▒░ ░▓  ▒▒▓▓▓ ▒▓▒▒▒▓▓▒▒▒▒▒▓▓▓▓▓▒░░░░░░░░▓▓▒░  ▒▓▓▒     
▓▓▓▓▓▓▓▓▓▓▓▒▒▓▓▒▒▒▓▓▒▒▒▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒▒▒▓ ░▓▓▒▒░ ░▓  ▒▒▓▓▒ ▒▒▒▒▒▓▓▒▒▒▒▒▒▓▓▓▓▒▒▒▒▒▒▒▒▒▓▓▒░  ▒▓▓▒     
▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
▓▓▓▓▒░░░░   ░░░░▒▒▓▓▒▒▒▓▒▒░░░▒▒▓▓▒░░░▒▓▓▓▒▒▓▓▒▒▒░░░░░▒▒▓▓▓▒▒▓▒▒▒▓▓▒░░░▒▒▓▓▒▒░░░░░░░░░▒▒▒▒░░▒▓▓▓▓▓▓▓▓
▓▓▓▓▓▓▒▒░   ░▒▒▓▓▓▓▓▓▓▓▓▓▒░░░▒▓▓▓▓▒▒▒▓▓▓▓▒▓▓▓▓▒░    ░▒▓▓▓▓▒▓▓▓▓▓▓▓▓▒▒▒▒▓▓▓▓▓▓▒░░░░░▒▒▓▓▓▓▒▒▓▓▓▓▓▓▓▓▓
▓▓▓▓▓▓▒▒▒░░▒▒▒▒▓▓▓▓▓▓▓▓▓▓▓▒▒▒▓▓▓▓▓▓▓▓▓▓▓▓▒▓▓▓▓▓▒░░░░▒▓▓▓▓▓▒▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒▒▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓""")
                        break
                    else:
                        print("W eller w endast.")
                break
        else:
            funktioner.print_slow(f"{boss.namn} lyckades blockera attacken utan att ta skada")
        print("")
funktioner.print_slow("Tack för att du spelat spelet!")