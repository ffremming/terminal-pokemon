from random import randint

class Pokemon:
    def __init__ (self,navn,angrep,angrep2,HP,Att,Def,S_Att,S_Def,Spd,pokedex,lvl,):
        self.navn = navn
        self.angrep = angrep
        self.angrep1_antall = 15
        self.angrep2 = angrep2
        self.angrep2_antall = 5
        self.HP = HP
        self.Att = Att
        self.Def = Def
        self.S_Att = S_Att
        self.S_Def = S_Def
        self.Spd = Spd
        self.pokedex = pokedex
        self.lvl = lvl
        self.aktuell_HP = self.HP/100 * self.lvl

    def hent_Spd(self):
        return self.Spd

    def hent_antall_angrep(self,verdi):
        if verdi == 1:
            return self.angrep1_antall
        else:
            return self.angrep2_antall

    def hent_HP(self):
        return float(self.HP/100 * self.lvl)

    def endre_liv(self,verdi):
        self.aktuell_HP += verdi


    def hent_aktuell_HP(self):
        return float(self.aktuell_HP)
        
    def hent_Att(self):
        print(self.Att /100 * self.lvl)
        return self.Att /100 * self.lvl
        

    def hent_angrep_1 ( self):
        return self.angrep

    def hent_angrep_2 ( self):
        return self.angrep2

    def endre_angrep_1(self,nytt):
        self.angrep = nytt

    def endre_angrep_2(self,nytt):
        self.angrep2 = nytt


    def tilfeldig_angrep(self):
        verdi = randint(0,1)
        if verdi == 1:
            if randint(0,2)!= 0:
                print(f"{self} bruker {self.angrep2}!")
                return self.hent_Att() * 1.5
            else:
                print(self.navn + " bomma!")
        else:
             return self.hent_Att()

    def __str__(self):
        return self.navn

    def hent_pokedex(self):
        return self.pokedex

    def hent_navn(self):
        return self.navn

    def hent_lvl(self):
        return self.lvl

    def xp(self):
        self.lvl += 1

    