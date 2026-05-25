from colorama import Fore,Back,Style

from pokemon import Pokemon
from random import randint
class Spiller:
    def __init__(self,x,y,rutenett):
        self.x = x
        self.y = y
        
        self.antall_baller = 0
        self.pokemon_samling = []
        self.pokedex = {}
        self.kamp_pokemon = []
        self.ting = {"pokeball":50,"potion" : 0,"repel":0}
        self.repel = False
        self.penger = 0
        self.husx = 0
        self.husy = 0
        self.hus = False
        self.cd = {"rock_smash":1,"cut":1}
        self.retning = None
        self.rutenett = rutenett

    def hent_koordinat(self):
        return [self.x,self.y]

    def høyre(self):    
        self.x += 1
        
    def venstre(self):    
        self.x += -1

    def ned(self):    
        self.y += 1

    def opp(self):    
        self.y += -1

    def fang_pokemon(self,pokemon):
        fanget = False
        inp = ""
        while not fanget and inp != "q":
            print(Back.WHITE,Fore.RED,"\n\\n\n\n\n\n\n\n\n\nantall pokeball: ",self.ting["pokeball"])
            if self.ting["pokeball"] > 0:
                self.ting["pokeball"] -= 1

                print("du kastet en ball")
                print(self.ting["pokeball"]," baller igjen")
                if randint(1,6) == 3:
                    print(f"{pokemon} er fanget!{Style.RESET_ALL}")
                    if pokemon.hent_pokedex() not in list(self.pokedex.keys()):
                            self.pokedex[pokemon.hent_pokedex()] = pokemon
                    (self.pokemon_samling).append(pokemon)
                    if len(self.kamp_pokemon)< 6:
                        self.kamp_pokemon.append(pokemon)
                    fanget = True

                
                if not fanget:
                    inp = input("\n(q) for å avslutte, enter for å fortsette")
            else:
                inp = "q"

    def åpne_bag(self):
        inp =  ""
        while inp != "q":
            inp = input(Back.WHITE+Fore.RED+"BAG:\n|kamp-pokemon: (k)|\n|ting:         (t)|\n|pokedex:      (p)|\n|gå ut:        (q)")

            if inp == "k":
                teller = 0
                for x in self.kamp_pokemon:
                    print(f" {teller} - {x.hent_navn():10} - lvl {x.hent_lvl()} - {x.hent_aktuell_HP():.2}/{x.hent_HP():.2} HP" )
                    teller += 1
                print()
                inp2 = ""
                while inp2 != "q":
                    inp2 = input("(q) for å gå ut, (nr) for å velge pokemon å administrere \n")
                    try:
                        pokemonen = self.kamp_pokemon[int(inp2)]
                    except:
                        break
                    print("angrep: ",pokemonen)
                    print("1: ",pokemonen.hent_angrep_1())
                    print("2: ",pokemonen.hent_angrep_2())
                    inp2 = input("\nvelg angrep å administrere :(1 eller 2), eller gå ut (q)")
                    if inp2 == 1:
                        angrepet = pokemonen.hent_angrep_1()
                    elif inp2 ==2:
                        angrepet = pokemonen.hent_angrep_2()
                    else:
                        break
                    
                    print(f"\n\n\n\n\n\n\n {angrepet} valgt")
                    handling = int(input("(0) bruk angrep\n(1) lær angrep"))
                    if handling == 0:
                        if angrepet == "rock_smash":
                            self.rock_smash()
                        elif angrepet == "cut":
                            self.cut()
                    elif handling == 1:
                        teller2 = 0
                        for x in self.cd:
                            print(f"{teller2} -  {x:10} - antall: {self.cd[x]}")
                            teller2 += 1
                        valgt_angrep = int(input("hvilket angrep velger du?"))
                        if valgt_angrep == 0:
                            teller3 = 0
                            for x in self.cd:
                                if valgt_angrep == teller3:
                                    if self.cd[x] >0:
                                        if inp2 == 1:   

                                            pokemonen.endre_angrep_1(x)
                                            print(x," lært!")
                                            break
                                        elif inp2 == 2:
                                            pokemonen.endre_angrep_1(x)
                                            print(x," lært!")
                                            break

                            


                    

            elif inp == "t":
                for x in range(len(self.ting)):
                    print(list(self.ting.keys())[x], self.ting[list(self.ting.keys())[x]])
                    
                inpu = input("(r) for repel, (p) for potion, (q) for å gå ut: ")
                if inpu == "r":
                    self.repel = True
                elif inpu == "p":
                    teller = 0
                    for x in self.kamp_pokemon:
                        
                        print(f"(|{teller}) - {x.hent_navn():10} - {x.hent_aktuell_HP():3}/{x.hent_HP():3} HP|")
                        teller += 1

                        inp = input(int("skriv nummer på pokemon du vil gi liv:"))
                        self.kamp_pokemon[inp]

            elif inp == "p":
                liste = (list(self.pokedex.keys()))
                for x in liste:
                    print(x, self.pokedex[x])
                print()
        print(f"{Style.RESET_ALL}")


    def legg_til_pokedex(self,pokemon):
        self.pokedex[pokemon.hent_pokedex()] = pokemon.hent_navn()


    def legg_til_ting(self,ting):
        

            self.ting[ting] += 1
        

    def angrip_pokemon(self,pokemon):
       if len(self.kamp_pokemon) > 0:
            teller = 0
            print("\n\n")
            print()
            for x in self.kamp_pokemon:
                        
                        print(f"{Back.WHITE}{Fore.RED}|{teller}) - {x} - {x.hent_aktuell_HP()}/{x.hent_HP()} HP|")
                        teller += 1

            inp2 = int(input("skriv nummer på pokemon du vil bruke:"))
            bruk_pokemon = self.kamp_pokemon[inp2]

            #inp3 = int(input((f"(1) - {bruk_pokemon.hent_angrep_1()} - antall: {bruk_pokemon.hent_antall_angrep(1)}\n(2) - {bruk_pokemon.hent_angrep_2()} - antall: {bruk_pokemon.hent_antall_angrep(1)}")))
            

            input_angrep = ""
            while input_angrep != "q" and bruk_pokemon.hent_aktuell_HP() > 0 and  pokemon.hent_aktuell_HP() > 0:
                print(f"\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n----------------------------------------------------------------\n{pokemon} -  {pokemon.hent_aktuell_HP():.2}/{pokemon.hent_HP():.2}HP   lvl{pokemon.hent_lvl()}\n\n                Min pokemon: {bruk_pokemon} -  {bruk_pokemon.hent_aktuell_HP():.2}/{bruk_pokemon.hent_HP():.2}HP  lvl {bruk_pokemon.hent_lvl()}\n----------------------------------------------------------------")
                
                inp3 = int(input((f"(1) - {bruk_pokemon.hent_angrep_1()} - antall: {bruk_pokemon.hent_antall_angrep(1)}\n(2) - {bruk_pokemon.hent_angrep_2()} - antall: {bruk_pokemon.hent_antall_angrep(1)}")))

                if inp3 == 1:
                    angrep = bruk_pokemon.hent_Att()

                elif inp3 == 2 and randint(1,3)<3:
                    angrep =bruk_pokemon.hent_Att() * 1.5
                else:
                    angrep = 0
                    print(f"{bruk_pokemon} bomma!")

                
                if pokemon.hent_Spd() > bruk_pokemon.hent_Spd():
                    try:
                        bruk_pokemon.endre_liv(-pokemon.tilfeldig_angrep())
                    except:
                        pass
                    if bruk_pokemon.hent_aktuell_HP() > 0:
                        pokemon.endre_liv(-angrep)
                else:
                    pokemon.endre_liv(-angrep)
                    if pokemon.hent_aktuell_HP() > 0:
                        
                        try:
                            bruk_pokemon.endre_liv(-pokemon.tilfeldig_angrep())
                        except:
                            #print(f"{pokemon} bomma!")
                            pass
                print(f"\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n----------------------------------------------------------------\n{pokemon} -  {pokemon.hent_aktuell_HP()}/{pokemon.hent_HP()}   lvl{pokemon.hent_lvl()}\n\n                Min pokemon: {bruk_pokemon} -  {bruk_pokemon.hent_aktuell_HP()}/{bruk_pokemon.hent_HP()}  lvl {bruk_pokemon.hent_lvl()}\n----------------------------------------------------------------")
                if input_angrep != "q" and bruk_pokemon.hent_aktuell_HP() > 0 and  pokemon.hent_aktuell_HP() > 0:
                    input_angrep = input("(q) for å avslutte, enter for å  fortsette: ")
                
                #print(f"\n\n----------------------------------------------------------------\n{pokemon} - lvl {pokemon.hent_lvl()} {pokemon.hent_aktuell_HP()/pokemon.hent_HP()}\n\n     Min pokemon: {pokemon} - lvl {pokemon.hent_lvl()} {pokemon.hent_aktuell_HP()/pokemon.hent_HP()}")

            if pokemon.hent_aktuell_HP() <= 0:
                bruk_pokemon.xp()
                print(f"{bruk_pokemon} vant!{Style.RESET_ALL}")
                return True
                
            elif bruk_pokemon.hent_aktuell_HP() <= 0:
                bruk_pokemon.aktuell_HP = 0
                print(f"{bruk_pokemon} døde{Style.RESET_ALL}")
                input3 = input("(q) for å avslutte, enter for å prøve igjen: ")
                if input3 != "q":
                    self.angrip_pokemon(pokemon)
                

    def hent_koordinat_hus(self,verdi):
        return [self.husx,self.husy]



    def legg_til_penger(self,verdi):
        self.penger += verdi
            


    def hent_repel(self):
        return self.repel

    def sett_retning(self,ret):
        self.retning = ret
    def rock_smash(self):
        self.rutenett.rock_smash()
    def cut(self):
        pass