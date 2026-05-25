from husceller import Husceller
from spiller import Spiller

class Hus:
    def __init__(self,spiller):
        self.x = 10
        self.y = 10
        self.spiller = spiller
        self.rutenett = []
        self.startx = 0
        self.stoppy = 8
        self.starty = 0
        self.stoppx = 8
        self.lag_hus()
    
    def lag_hus(self):
        for y in range(self.y): 
            liste = []
            for x in range (self.x):
                celle = Husceller(x,y)
                liste.append(celle)

    def skriv_ut(self):

        for y in self.rutenett:
            for x in y:
                print(x.hent_tegn(),end ="")
            print()

        """self.pokemon = False
        if self.stoppy <= self.y and self.stoppx <= self.x and self.starty >= 0 and self.startx >= 0:
            for y in range(self.starty,self.stoppy):
                for x in range(self.startx,self.stoppx):
                    if self.rutenett[y][x].er_hinder() and self.spiller.hent_koordinat() == [x,y]:
                        self.pokemon = True
                
                    print(self.rutenett[y][x].hent_tegn(),end ="")
            
                print(" ")
        
        else:
                
            
            for y in range(self.starty,self.stoppy):
                ja = False
                if y >= 0 and y < 99:
                    for x in range(self.startx,self.stoppx):
                        
                        if x >= 0 and x < 99:
                            ja = True
                            print(self.rutenett[y][x].hent_tegn(),end ="")
                        
                    if ja:
                        print()"""

    

