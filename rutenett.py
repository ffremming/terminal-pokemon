from celle import Celle
from spiller import Spiller
import random
from pokemon import Pokemon
from colorama import Fore,Back,Style
import time
from andre_spillere import Andre_spillere
from hus import Hus
from consoledraw import Console
import os
import sys

console = Console()

class Rutenett:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.rutenett = []
        #self.fiender = []
        self.spiller = Spiller(90,90,self)
        self.lag_rutenett()
        self.spiller_koordinat = self.spiller.hent_koordinat()
        self.verdi = 12
        self.koordinat(self.verdi)
        self.pokemon = False
        self.lag_alle_gress()
        self.lag_alle_hus()
        self.Hus = False
        

    def koordinat(self,verdi):
        self.startx = self.spiller_koordinat[0]-verdi
        self.stoppx = self.spiller_koordinat[0]+verdi +1
        self.starty = self.spiller_koordinat[1]-verdi+2
        self.stoppy = self.spiller_koordinat[1]+verdi-2 +1


    def spiller_på_ting(self):
        for y in self.rutenett:
            for x in y:
                if x.hent_pokeball() and x.hent_koordinat() == self.spiller.hent_koordinat():

                    self.spiller.legg_til_ting("pokeball")
                    x.fjern_pokeball()
                elif x.er_inngang() and x.hent_koordinat() == self.spiller.hent_koordinat():
                    self.inngang_til_hus()

    def inngang_til_hus(self):
        self.Hus = True
    def lag_rutenett(self):
        for y in range(self.y):
            liste = []
            for x in range(self.x):
                celle = Celle(x,y,self.spiller)
                if random.randint(1,20)== 5:
                    celle.gjør_hinder_anker()
                #elif random.randint(1,50):
                    #celle.gjør_andre_spiller()
                    #self.fiender.append(Andre_spillere(celle.hent_koordinat()[0],celle.hent_koordinat()[1],self.spiller,self.rutenett))
                elif random.randint(1,25) == 1:
                    celle.gjør_pokemon_ball()
                elif random.randint(1,80) == 2:
                    celle.gjør_anker()
                elif random.randint(1,30) == 2:
                    celle.gjør_stein()
                

                liste.append(celle)
            self.rutenett.append(liste)

    def sjekk_andre_spillere(self):
        for fiende in self.fiender:
            fiende.sjekk_om_spiller()



    def lag_gress(self,celle):
        bredde = random.randint(0,3)
        høyde = random.randint(0,3)
        xx = celle.hent_koordinat()[0]
        yy = celle.hent_koordinat()[1]

        for x in range(xx-bredde,xx+bredde):
            for y in range(yy-høyde,yy+høyde):
                try:
                    
                    if random.randint(0,3)!= 0:
                        self.hent_celle(x,y).gjør_hinder()
                except:
                    pass    

    def lag_alle_gress(self):
        for y in self.rutenett:
            for x in y:
                if x.er_hinder_anker():
                    self.lag_gress(x)
                    #print(x,"lag hus",x.hent_koordinat())

    def lag_alle_hus(self):
        for y in self.rutenett:
            for x in y:
                if x.er_anker():
                    self.lag_hus(x)
                    #print(x,"lag hus",x.hent_koordinat())
    def lag_hus(self,celle):

        bredde = random.randint(1,3)
        høyde = random.randint(0,2)
        xx = celle.hent_koordinat()[0]
        yy = celle.hent_koordinat()[1]

        for x in range(xx-bredde,xx+bredde):
            for y in range(yy-høyde,yy+høyde):
                try:
                    if x == xx and y == yy+høyde-1:
                        self.hent_celle(x,y).gjør_inngang()
                    self.hent_celle(x,y).gjør_hus()
                except:
                    pass        #hvis None blir returnert vil den ikke bli hus.
    def hent_celle(self,x,y):
        try:
            if self.rutenett[y][x] != None:
                return self.rutenett[y][x]
        except:
            pass


    def skriv_ut(self):
        #with console:
            string = ""
            if self.Hus:
                Hus(self.spiller).skriv_ut()
                self.pokemon = False
            else:
                self.pokemon = False
                if self.stoppy <= self.y and self.stoppx <= self.x and self.starty >= 0 and self.startx >= 0:
                    for y in range(self.starty,self.stoppy):
                        for x in range(self.startx,self.stoppx):
                            if self.rutenett[y][x].er_hinder() and self.spiller.hent_koordinat() == [x,y]:
                                self.pokemon = True
                            string += self.rutenett[y][x].hent_tegn()

                            #print(self.rutenett[y][x].hent_tegn(),end ="")
                    
                        #print()
                        string += "\n"
                    os.system('cls')
                    print(string)
                
                else:
                    string = ""
                    nyverdi = self.verdi
                    for y in range(self.starty,self.stoppy):
                        ja = False
                        if y >= 0 and y < 99:
                            for x in range(self.startx,self.stoppx):
                                
                                if x >= 0 and x < 99:
                                    ja = True
                                    if self.rutenett[y][x].er_hinder() and self.spiller.hent_koordinat() == [x,y]:
                                        self.pokemon = True
                                    string  += self.rutenett[y][x].hent_tegn()
                                    #print(self.rutenett[y][x].hent_tegn(),end ="")
                                
                            if ja:
                                #print()
                                string += "\n"
                    os.system('cls')
                    print(string)
                    
          
    def spiller_beveg(self,retning):
        x = self.spiller.hent_koordinat()[0]
        y = self.spiller.hent_koordinat()[1]
        if retning == "h" and x < self.x-2 and not self.hent_celle(x+1,y).er_blokkade():
            self.spiller.høyre()
        elif retning == "v" and x> 0 and not self.hent_celle(x-1,y).er_blokkade():
            self.spiller.venstre()
        elif retning == "o" and y> 0 and not self.hent_celle(x,y-1).er_blokkade():
            self.spiller.opp()
        elif retning == "n" and y< self.y -2 and not self.hent_celle(x,y+1).er_blokkade():
            self.spiller.ned()
        elif retning == "b":
            self.spiller.åpne_bag()
            self.skriv_ut()

    def sjekk_pokemon(self):
        
        if self.pokemon and random.randint(2,5) == 5 and not self.spiller.hent_repel():
            
            self.pokemon_angrep()
        

    def pokemon_angrep(self):
        
        tilfeldig_verdi = random.randint(1,151)
        fil = open("pokemon.txt")
        teller = 0
        nyteller = 0
        for linje in fil:
            if teller == tilfeldig_verdi:
                if nyteller == 1:

                    linjeliste = linje.split()

                    #print(linjeliste)
                    pokemon_navn = linjeliste[0]
                    abilty1 = linjeliste[1]
                if nyteller == 2:
                    linjeliste = linje.split()
                    #print(linjeliste)
                    ability2 = linjeliste[0]
                    hp = linjeliste[1]	
                    Att	 = linjeliste[2]
                    Def	= linjeliste[3]
                    S_Att	= linjeliste[4]
                    S_Def	=linjeliste[5]
                    Spd = linjeliste[6]
                #if nyteller == 0:
                    #pokedex = linje.strip("#")
                nyteller += 1
            
            if linje[0] == "#":
                    teller += 1
                    pokedex = int(linje.strip("#").strip("\n").strip("\t"))
                
            if teller > tilfeldig_verdi:
                break
        time.sleep(0.3)
        lvl = random.randint(1,9)
        pokemon = Pokemon(pokemon_navn,abilty1,ability2,int(hp),int(Att),Def,S_Att,S_Def,Spd,pokedex,lvl)
        streng = """
────────▄███████████▄────────
─────▄███▓▓▓▓▓▓▓▓▓▓▓███▄─────
────███▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓███────
───██▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓██───
──██▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓██──
─██▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓██─
██▓▓▓▓▓▓▓▓▓███████▓▓▓▓▓▓▓▓▓██
██▓▓▓▓▓▓▓▓██░░░░░██▓▓▓▓▓▓▓▓██
██▓▓▓▓▓▓▓██░░███░░██▓▓▓▓▓▓▓██
███████████░░███░░███████████
██░░░░░░░██░░███░░██░░░░░░░██
██░░░░░░░░██░░░░░██░░░░░░░░██
██░░░░░░░░░███████░░░░░░░░░██
─██░░░░░░░░░░░░░░░░░░░░░░░██─
──██░░░░░░░░░░░░░░░░░░░░░██──
───██░░░░░░░░░░░░░░░░░░░██───
────███░░░░░░░░░░░░░░░███────
─────▀███░░░░░░░░░░░███▀─────
────────▀███████████▀────────"""
        for x in streng:
            print(x,end ="")
            sys.stdout.flush()
            time.sleep(0.0001)
        """print(f"{Back.WHITE}         ")
            time.sleep(0.1)
            print(f"{Back.RED}           ")
            time.sleep(0.1)"""
        
        string = (f"{Back.WHITE}{Fore.RED}\n\n\n\n\ndu blir angrepet av en pokemon!\n{pokemon}, HP: {pokemon.hent_HP():.2},lvl: {pokemon.hent_lvl()}\nangrip/fang/røm - a/f/r :\n{Style.RESET_ALL}")
        for x in string:
            print(x,end = "")
            sys.stdout.flush()
            
            time.sleep(0.05)
        time.sleep(1)
        
        inppokemon = ""
        while inppokemon == "":
            inppokemon = input("")
            if inppokemon == "f":
                self.spiller.fang_pokemon(pokemon)
            elif inppokemon  == "a":
                print(111)
                self.spiller.angrip_pokemon(pokemon)
            elif inppokemon == "r":
                print(f"du kom deg unna trygt{Style.RESET_ALL}")
        time.sleep(1.5)
        self.skriv_ut()
        
    
                
                    
    def rock_smash(self,retning1):
        x = self.spiller.hent_koordinat()[0]
        y = self.spiller.hent_koordinat()[1]
        if retning == "h":
            self.hent_celle(x+1,y).knus()
        elif retning == "v" and x> 0 and not self.hent_celle(x-1,y).er_blokkade():
            self.spiller.venstre()
        elif retning == "o" and y> 0 and not self.hent_celle(x,y-1).er_blokkade():
            self.spiller.opp()
        elif retning == "n" and y< self.y -2 and not self.hent_celle(x,y+1).er_blokkade():
            self.spiller.ned()

        

    def oppdatering(self,retning):
        self.spiller_beveg(retning)
        self.spiller_koordinat = self.spiller.hent_koordinat()
        self.koordinat(self.verdi)
        self.skriv_ut()
        self.spiller.sett_retning(retning)
        self.spiller_på_ting()
        self.sjekk_pokemon()
        
        sys.stdout.flush()
            
    def clear_input(self):
        os.system('cls')
        


r = Rutenett(100,100)

r.skriv_ut()

retning = "o"
for x in range(1000):
    
    inp = input("skriv retning(h,v,o,n), bag (b) eller enter")
    sys.stdout.flush()
    if inp != "":
        retning = inp
    
    

    
    r.oppdatering(retning)
    