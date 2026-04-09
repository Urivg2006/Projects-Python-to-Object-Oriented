class cotxe:
    def __init__(self, marca, model, rodes, portes, motor, color, combustible, nivell):
        self.marca=marca
        self.model=model
        self.rodes=rodes
        self.portes=portes
        self.motor=motor
        self.color=color
        self.combustible=combustible
        self.nivell=nivell

    def mostrar (self):
        print("- Marca: " + self.marca + "\n - Model: " + self.model + "\n - Rodes: " + self.rodes 
              + "\n - Portes: " + str(self.portes) + "\n - Motor: " + str(self.motor) 
              + "\n - Color: " + self.color + "\n - Combustible: " + self.combustible 
              + "\n - Nivell de combustible: " + self.nivell)
    """ def display(self):
    print("- Make: " + self.make + "\n - Model: " + self.model + "\n - Wheels: " + self.wheels 
          + "\n - Doors: " + str(self.doors) + "\n - Engine: " + str(self.engine) 
          + "\n - Color: " + self.color + "\n - Fuel type: " + self.fuel_type 
          + "\n - Fuel level: " + self.level)"""
    
    def canvi_color (self, color_nou):
        self.color = color_nou
        return
    
    def canvi_combustible (self, nivell_nou):
        self.canvi_combustible=nivell_nou
        return