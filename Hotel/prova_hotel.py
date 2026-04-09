from hotel import tipus_habitacions
'''grup1 = tipus_habitacions(10, "Unica")
grup2 = tipus_habitacions(20, "Doble")
grup3 = tipus_habitacions(30, "Familiar")

grup1.ocupar_habitacio(4)    
grup2.ocupar_habitacio(7)
grup3.ocupar_habitacio(12)

grup1.mostrar_habitacions()
grup2.mostrar_habitacions()
grup3.mostrar_habitacions()

grup1.mostrar_habitacions_ocupades()
grup2.mostrar_habitacions_ocupades()
grup3.mostrar_habitacions_ocupades()

grup1.mostrar_habitacions_lliures()
grup2.mostrar_habitacions_lliures()
grup3.mostrar_habitacions_lliures()

grup1.alliberar_habitacio(4)
grup2.alliberar_habitacio(7)
grup3.alliberar_habitacio(12)

grup1.mostrar_habitacions()
grup2.mostrar_habitacions()
grup3.mostrar_habitacions()
'''
from personal import client
'''

client1 = client("Alex", "Nelson", "Barenys", "4567829392J", 3, 7, "12/6/2023", "19/6/2023", 2)
client2 = client("Oriol", "Virgili", "Garrigos", "37488629384V", 2, 3, "18/4/2023", "21/4/2023", 6)

client1.mostrar_client()
client2.mostrar_client()

client1.sortida_client()
client1.mostrar_client()

client2.sortida_client()
client2.mostrar_client()

client1.nova_visita_client(8, 4, "23/6/2024", "31/6/2024", 3)
client1.mostrar_client()

client2.nova_visita_client(5, 7, "31/03/2024" , "5/04/2024", 5)
client2.mostrar_client(

from clientela import clientela
client1 = client("Alex", "Nelson", "Barenys", "4567829392J", 3, 7, "12/6/2023", "19/6/2023", 2)
client2 = client("Oriol", "Virgili", "Garrigos", "37488629384V", 2, 3, "18/4/2023", "21/4/2023", 6)

llista_clients = clientela()
llista_clients.introduir_client(client2)
llista_clients.actualitzar_client(client)
llista_clients.existeix_client(client)
llista_clients.recuperar_client(client)
llista_clients.llistar_clients()

grup1 = tipus_habitacions(10, "Unica")
grup2 = tipus_habitacions(20, "Doble")
grup3 = tipus_habitacions(30, "Familiar")

grup1.ocupar_habitacio(0)
grup1.ocupar_habitacio(1)
print(grup1.buscar_habitacio_lliure())'''

