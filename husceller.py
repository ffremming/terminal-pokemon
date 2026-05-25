class Husceller:
    def __init__(self,x,y):
        self.x = x  
        self.y = y  
        self.hinder = False

    def hent_tegn(self):
        if self.hinder:
            return "H"
        else:
            return "▒▒"
        