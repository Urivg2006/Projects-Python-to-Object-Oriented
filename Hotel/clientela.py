#Importem la classe client per a poder treballar amb ella
from personal import client

#Creem una clase amb la variable que necesitem
class clientela:
    def __init__(self):
        self.llista_clients = []
    #Creem una funció per a introduir un client a la llista
    def introduir_client(self,client):
        self.llista_clients.append(client)
        return 0
    #Creem una funció per a buscar si un client donat existeix en la llista
    def existeix_client(self,dni):
        for client in self.llista_clients:
            if client.dni == dni:
                return dni
        return -1
    #Creem una funció per a cambiar la informació d'un client de la llista que ja existeix
    def actualitzar_client(self, client_modificat):
        dni = client_modificat.dni
        cont = 0
        trobat = False
        while cont < len(self.llista_clients) and trobat == False:
            client_llista = self.llista_clients[cont]
            if client_llista.dni == dni:
                trobat = True
            cont = cont + 1
        if trobat:
            self.llista_clients[cont-1] = client_modificat
            return 0
        else:
            return -1
    #Creem una funció per a recuperar un client de la llista  
    def recuperar_client(self,dni):
        cont = 0
        trobat = False
        while cont < len(self.llista_clients) and trobat == False:
            client_llista = self.llista_clients[cont]
            if client_llista.dni == dni:
                return client_llista
            cont = cont + 1
        
        if trobat == False:
            return -1
    #Creem una funcó per a printar tots els clients de la llista
    def llistar_clients (self):
        cont = 0
        while cont < len(self.llista_clients):
            client_llista = self.llista_clients[cont]
            client_llista.mostrar_client()
            cont = cont + 1