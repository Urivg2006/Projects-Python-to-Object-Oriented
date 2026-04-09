class Estudiant:
    def __init__ (self,nom, cognom, DNI, alçada,pes,nacionalitat):
        self.nom=nom
        self.cognom=cognom
        self.DNI=DNI
        self.alçada=alçada
        self.pes=pes
        self.nacionalitat=nacionalitat

    def mostrar (self):
        print("-DNI:" + self.DNI + "\n-nom i cognoms:" + self.nom + " " + self.cognom + "\n-alçada:" + str(self.alçada) 
          + "\n-pes:" + str(self.pes) + "\n-nacionalitat:" + self.nacionalitat)