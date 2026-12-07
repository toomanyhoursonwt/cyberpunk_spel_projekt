import random as rand
import time
def skada(kraft, halsa):
    kraft = kraft * 1.5
    kraft = kraft + rand.randint(-5, 5)
    halsa = halsa - kraft
    return int(halsa)

def parera(forsvar):
    forsvar = forsvar/25
    if forsvar > rand.uniform(0.0, 1.0):
        return True
    else:
        return False

def halsa(halsa):
    hp = halsa * 10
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
