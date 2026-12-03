import random as rand
import time
def skada(kraft, hälsa):
    kraft = kraft * 1.5
    kraft = kraft + rand.randint(-5, 5)
    hälsa = hälsa - kraft
    return int(hälsa)

def parera(försvar):
    försvar = försvar/25
    if försvar > rand.uniform(0.0, 1.0):
        return True
    else:
        return False

def halsa(hälsa):
    hp = hälsa * 10
    return hp
    
def steg():
    stegalternativ = rand.randint(1, 3)
    return stegalternativ


def start_attack(medvetenhet):
    medvetenhet = medvetenhet/30
    if medvetenhet > rand.uniform(0.0, 1.0):
        return True
    else:
        return False

def print_slow(txt):
    for x in txt:                     
        print(x, end='', flush=True)  
        time.sleep(0.0045)
    print() 

def exp(xp):
    exp = rand.randint(250, 500)
    return xp + exp

def level(xp, fiendenummer):
    level = 250 * 1.4**fiendenummer
    if xp >= level:
        return True
    else:
        return False
