from random import randint
from pokemon import Pokemon
from colorama import Fore,Back,Style



class Andre_spillere:
    def __init__(self,x,y,spiller,rutenett):
        self.x = x
        self.y = y
        self.pokemons = []
        self.spiller = spiller
        self.legg_til_pokemon()
        self.legg_til_pokemon()
        self.rutenett = rutenett


    def legg_til_pokemon(self):
        tilfeldig_verdi = randint(1,151)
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

        lvl = randint(1,9)
        pokemon = Pokemon(pokemon_navn,abilty1,ability2,int(hp),int(Att),Def,S_Att,S_Def,Spd,pokedex,lvl)
        self.pokemons.append(pokemon)

    def angrip_spiller(self):
        print("Trener angriper deg!")
        if self.spiller.angrip(self.pokemons[0]):
            if self.spiller.angrip(self.pokemons[1]):
                verdi = randint(30,130)
                print(f"\n\n {verdi} pokecoins til deg")
                self.spiller.legg_til_penger(verdi)

            
    
    def sjekk_om_spiller(self):
        for y in range(self.y-1,self.y +2):
            for x in range (self.x-1,self.x+2):
                if self.spiller.hent_koordinat() ==[x,y]:
                    self.angrip_spiller()