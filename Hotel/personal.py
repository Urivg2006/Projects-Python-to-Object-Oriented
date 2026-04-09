class client:
    #Primer definim totes les variables que tindrà la nostra clase client
    def __init__(self, nom, cognom_1, cognom_2, dni, habitacio, tipus,  nits, entrada, sortida, regim):
        self.nom = nom
        self.cognom_1 = cognom_1
        self.cognom_2 = cognom_2
        self.dni = dni
        self.habitacio = habitacio
        self.tipus = tipus
        self.nits = nits
        self.entrada = entrada
        self.sortida = sortida
        if not regim in range (1,5):
            regim = "***"
        self.regim = regim
    #Ara creem la funció per a printar un client especific y totes les seves variables
    def mostrar_client (self):
        print("- Mostrant client: \n \n - Nom: " + self.nom + "\n - Primer cognom: " + self.cognom_1 + "\n - Segon cognom: " + self.cognom_2 + "\n - DNI: " + self.dni + " \n - Habitació: " + str(self.habitacio) + "\n - Nits: " + str(self.nits) + "\n - Data de entrada: " + self.entrada + "\n - Data de sortida: " + self.sortida + "\n - Règim: " + str(self.regim))
    #Aquesta funció serveix per a denominar a un client com que està fora del hotel
    def sortida_client (self):
        self.habitacio = -1
        self.tipus = ""
        self.nits = -1
        self.entrada = ""
        self.sortida = ""
        self.regim = -1
    #Aquesta funció es per a fer que un client que ha sortit del hotel fer hi la entrada una altra vegada
    def nova_visita_client (self, habitacio, tipus, nits, entrada, sortida, regim):
        self.habitacio = habitacio
        self.tipus = tipus
        self.nits = nits
        self.entrada = entrada
        self.sortida = sortida
        self.regim = regim