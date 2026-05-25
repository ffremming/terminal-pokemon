from colorama import Fore,Back,Style


class Celle:
    def __init__(self,x,y,spiller):
        self.x = x  
        self.y = y
        self.hinder = False
        self.spiller = spiller
        self.er_på_hinder = False
        self.pokemon_ball = False
        self.naboer = []
        self.hus = False
        self.anker = False
        self.inngang = False
        self.er_på_inngang = False
        self.hinder_anker = False
        self.andre_spillere = False
        self.stein = False

    def er_blokkade(self):
        if self.hus or self.stein or self.andre_spillere:
            return True
    def knus(self):
        if self.stein:
            self.knus_stein()

    def gjør_stein (self):
        self.stein = True
        self.hinder = False
    def knus_stein(self):
        self.stein = False

    def er_stein(self):
        return self.stein

    def gjør_andre_spiller(self):
        self.andre_spillere = True

    def er_andre_spiller(self):
        return self.andre_spillere

    def gjør_hinder_anker(self):
        self.hinder_anker = True

    def er_hinder_anker(self):
        return self.hinder_anker


    def gjør_inngang(self):
        self.inngang = True

    def er_inngang(self):
        return self.inngang

    def gjør_anker(self):
        self.anker = True

    def er_anker(self):
        return self.anker

    def legg_til_nabo(self,nabo):
        self.naboer.append(nabo)
    
    def gjør_hus(self):
        self.hus = True

    def er_hus(self):
        return self.hus


    def er_hinder(self):
        return self.hinder

    def gjør_hinder(self):
        self.hinder = True

    def hent_koordinat(self):
        return [self.x,self.y]

    def hent_tegn(self):
        self.er_på_hinder = False
        self.er_på_inngang = False
        if self.hent_koordinat() == self.spiller.hent_koordinat():
            if self.er_hinder():
                self.er_på_hinder = True
                bakgrunn = Back.GREEN
                fore = Fore.GREEN
            elif self.er_inngang():
                self.er_på_inngang = True
                bakgrunn = Back.BLACK
                fore = Fore.GREEN
            else:
                bakgrunn = Back.WHITE
                fore = Fore.WHITE
            return f"{bakgrunn}{Fore.BLUE}O{fore}▒{Style.RESET_ALL}"

        elif self.andre_spillere:
            return f"{Back.WHITE}{Fore.YELLOW}O▒{Style.RESET_ALL}"

        elif self.inngang:
            return f"{Back.BLACK}▒▒{Style.RESET_ALL}"

            
        elif self.hus:
            return f"{Back.RED}{Fore.BLACK}▒▒{Style.RESET_ALL}"


        elif self.pokemon_ball:
            return f"{Back.WHITE}{Fore.RED}°{Fore.WHITE}▒{Style.RESET_ALL}"

        elif self.hinder:
            return f"{Back.GREEN}{Fore.BLUE}~~{Style.RESET_ALL}"
        
        elif self.stein:
            return f"{Back.BLACK}{Fore.WHITE}^^{Style.RESET_ALL}"

        else:
            return f"{Back.WHITE}▒▒{Style.RESET_ALL}"

    def er_på_hinder1(self):
        
        return self.er_på_hinder

    def gjør_pokemon_ball(self):
        self.pokemon_ball = True
        self.hinder = False

    def hent_pokeball(self):
        return self.pokemon_ball

    def fjern_pokeball(self):
        self.pokemon_ball = False