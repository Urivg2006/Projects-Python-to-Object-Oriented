class tipus_habitacions:
    #Definim la clase amb totes les variables necesaries
    def __init__(self,nombre_habitacions,tipus):
        self.nombre_habitacions=nombre_habitacions
        self.tipus=tipus
        self.llista = []
        for x in range (0 ,nombre_habitacions): 
            self.llista.append("\033[1mlliure\033[0m")
    #Creem una funció per a que una habitació consti com a ocupada 
    def ocupar_habitacio(self,habitacio):
        if habitacio >= 0 and habitacio <= self.nombre_habitacions:
            self.llista[habitacio] = "\033[1mocupada\033[0m"
            return 0
        else:
            return -1
    #Creem una funció per a alliberar una habitació previament ocupada
    def alliberar_habitacio(self,habitacio):
        if habitacio >= 0 and habitacio <= self.nombre_habitacions:
            self.llista[habitacio] = "\033[1mlliure\033[0m"
            return 0
        else:
            return -1
    #Creem una funció per a printar el estat de totes les habitacións
    def mostrar_habitacions(self):
        print("El estat en el que están les habitacions és: ")
        for x in range (0 ,self.nombre_habitacions): 
            print("Habitació numero " + str(x) + " " +  self.llista[x])
    #Creem una funció pper a printar només les habitación ocupades
    def mostrar_habitacions_ocupades(self):
        for x in range (0 ,self.nombre_habitacions): 
            if self.llista[x] != "\033[1mlliure\033[0m":
                print("Habitació numero " + str(x) + " està \033[1mocupada \033[0m")
    #Creem una funció per a printar només les habitacións lliures
    def mostrar_habitacions_lliures(self):
        for x in range (0 ,self.nombre_habitacions): 
            if self.llista[x] == "\033[1mlliure\033[0m":
                print("La habitació numero " + str(x) +  " està \033[1mlliure \033[0m")
    #Creem una funció per a buscar la primera habitació que estigui lliure
    def buscar_habitacio_lliure(self):
        z=0
        while z < len(self.llista):          
            if self.llista[z] == "\033[1mlliure\033[0m":
                return z
            z = z + 1
            
        return -1

