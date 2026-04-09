#Importem tot el que hem fet en les anteriors activitats
import os
from hotel import tipus_habitacions
from personal import client
from clientela import clientela

#Creem les llistes on posarem els clients fent servir la funció "tipus_habitacions"
individual = tipus_habitacions(15, "Individual")
doble = tipus_habitacions(10, "Doble")
triple = tipus_habitacions(5, "Triple")
clientela_hotel = clientela()

c1 = client("Pep", "Pedret", "Coll", "12345678A", 0, "individual", 2, "07/02/23", "09/02/23", 1)
clientela_hotel.introduir_client(c1)
individual.ocupar_habitacio(0)

c2 = client("Pau", "Olmo", "Cuevas", "12345678B", 0, "doble", 2, "17/02/23", "19/02/23", 1)
clientela_hotel.introduir_client(c2)
doble.ocupar_habitacio(0)

c3 = client("Maria", "Pol", "Llaveria", "12345678C", 1, "individual", 3, "07/02/23", "10/02/23", 1)
clientela_hotel.introduir_client(c3)
individual.ocupar_habitacio(1)

c4 = client("Nadia", "García", "Canadell", "12345678D", 0, "triple", 2, "27/02/23", "29/02/23", 1)
clientela_hotel.introduir_client(c4)
triple.ocupar_habitacio(0)

cont = 0
#fem un while amb un contador que vam fer anteriorment per a que el menú es repeteixi fins a que es decideixi sortir del menú amb la opció de sortir
while cont == 0:
    #Mostrem opcions del menu amb negreta(\033[1m i \033[0m)
    num = int(input("\n\n\033[1mAquestes son les teves opcions disponibles, si us plau premi el numero que acompanya cada opció per executarla:\n\n 1. MOSTRAR TOTES LES HABITACIONS DE L'HOTEL\n 2. MOSTRAR TOTES LES HABITACIONS LLIURES DE L'HOTEL\n 3. MOSTRAR TOTES LES HABITACIONS OCUPADES DE L'HOTEL\n    -------------------------------------------------------------  \n 4. MOSTRAR TOTES LES HABITACIONS INDIVIDUALS DE L'HOTEL\n 5. MOSTRAR TOTES LES HABITACIONS INDIVIDUALS LLIURES DE L'HOTEL\n 6. MOSTRAR TOTES LES HABITACIONS INDIVIDUALS OCUPADES DE L'HOTEL\n    -------------------------------------------------------------  \n 7. MOSTRAR TOTES LES HABITACIONS DOBLES DE L'HOTEL\n 8. MOSTRAR TOTES LES HABITACIONS DOBLES LLIURES DE L'HOTEL\n 9. MOSTRAR TOTES LES HABITACIONS DOBLES OCUPADES DE L'HOTEL\n    -------------------------------------------------------------  \n10. MOSTRAR TOTES LES HABITACIONS TRIPLES DE L'HOTEL\n11. MOSTRAR TOTES LES HABITACIONS TRIPLES LLIURES DE L'HOTEL\n12. MOSTRAR TOTES LES HABITACIONS TRIPLES OCUPADES DE L'HOTEL\n    -------------------------------------------------------------  \n13. MOSTRAR TOTS ELS CLIENTS DE L'HOTEL\n14. BUSCAR UN CLIENT\n15. CREAR UN CLIENT\n    -------------------------------------------------------------  \n16. FER ENTRADA DEL CLIENT\n17. FER SORTIDA DEL CLIENT\n18. Imprimir factura del client\n19. SORTIR \n  \nHas seleccionat \033[0m "  )) 
    print("\033[1m-----------------------------------------------------------------\033[0m")
    if num == 1:
        print("\n\033[1mMostraré totes les habitacions: \033[0m")
    #Fem servir la funció de mostrar totes les habitacions de tots els tipus
        individual.mostrar_habitacions()
        doble.mostrar_habitacions()
        triple.mostrar_habitacions()
    elif num == 2:
    #Fem servir la funció de mostrar totes les habitacions lliures de tots els tipus
        print("\n\033[1mMostraré totes les habitacions lliures del hotel: \033[0m")
        individual.mostrar_habitacions_lliures()
        doble.mostrar_habitacions_lliures()
        triple.mostrar_habitacions_lliures()
    #Fem servir la funció de mostrar totes les habitacions ocupades de tots els tipus
    elif num == 3:
        print("\n\033[1mMostraré totes les habitacions ocupades: \033[0m")
        individual.mostrar_habitacions_ocupades()
        doble.mostrar_habitacions_ocupades()
        triple.mostrar_habitacions_ocupades()
    #Fem servir la funció de mostrar totes les habitacions en només les de tipus individual
    elif num == 4:
        print("\n\033[1mMostraré totes les habitacions individuals del hotel \033[0m")
        individual.mostrar_habitacions()
    #Fem servir la funció de mostrar totes les habitacions lliures en només les de tipus individual
    elif num == 5:
        print("\n\033[1mMostraré totes les habitacions individuals del hotel que estiguin lliures: \033[0m")
        individual.mostrar_habitacions_lliures()
    #Fem servir la funció de mostrar totes les habitacions ocupades en només les de tipus individual
    elif num == 6:
        print("\n\033[1mMostraré totes les habitacions individuals que estiguin ocupades: \033[0m")
        individual.mostrar_habitacions_ocupades()
    #Fem servir la funció de mostrar totes les habitacions en només les de tipus doble
    elif num == 7:
        print("\n\033[1mMostraré totes les habitacions dobles del hotel: \033[0m")
        doble.mostrar_habitacions()
    #Fem servir la funció de mostrar totes les habitacions lliures en només les de tipus doble
    elif num == 8:
        print("\n\033[1mMostraré totes les habitacions dobles del hotel que estiguin lliures \033[0m")
        doble.mostrar_habitacions_lliures()
    #Fem servir la funció de mostrar totes les habitacions ocupades en només les de tipus doble
    elif num == 9:
        print("\n\033[1mMostraré totes les habitacions dobles del hotel que estiguin ocupades \033[0m")
        doble.mostrar_habitacions_ocupades()
    #Fem servir la funció de mostrar totes les habitacions en només les de tipus triple
    elif num == 10:
        print("\n\033[1mMostraré totes les habitacions triples del hotel \033[0m")
        triple.mostrar_habitacions()
    #Fem servir la funció de mostrar totes les habitacions lliures en només les de tipus triple
    elif num == 11:
        print("\n\033[1mMostraré totes les habitacions triples del hotel que estiguin lliures: \033[0m")
        triple.mostrar_habitacions_lliures()
    #Fem servir la funció de mostrar totes les habitacions ocupades en només les de tipus triple
    elif num == 12:
        print("\n\033[1mMostraré totes les habitacions triples que estiguin ocupades: \033[0m")
        triple.mostrar_habitacions_ocupades()
    #Fem servir la funció de llistar clients per a mostrar tots els clients
    elif num == 13:
        print("\n\033[1mMostraré tots els clients de l'hotel: \033[0m")
        clientela_hotel.llistar_clients()
    #Fem servir la funció recuperar client per a seleccionar un client especific el qual hem de buscar
    elif num == 14:
        print("\n\033[1mBuscaré un client específic del hotel: \033[0m")
        dni_buscar = str(input("Si us plau introdueixi el DNI del client que s'ha de buscar: "))
        client_recuperat = clientela_hotel.recuperar_client(dni_buscar)
        client_recuperat.mostrar_client()  # type: ignore
    #Creem un client amb totes les variables
    elif num == 15:
        print("\n\033[1mCrearé un client: \033[0m")
        nom_intro= str(input("Introdueixi el seu nom si us plau: "))
        cognom1_intro = str(input("Introdueixi el seu primer cognom si us plau: "))
        cognom2_intro = str(input("Introdueixi el seu segon cognom si us plau: "))
        dni_intro = str(input("Introdueixi el seu DNI si us plau: "))
        habitacio_intro = int(input("Introdueixi el nombre de la habitació si us plau: "))
        tipus_habitacio = str(input("Quin tipus d'habitació vol? individual, doble o triple? "))
        nits_intro = int(input("Introdueixi el nombre de nits que estarà: "))
        entrada_intro= str(input("Introdueixi la seva data d'entrada: "))
        sortida_intro = str(input("Introdueixi la data de sortida si us plau: "))
        regim_intro = int(input("Quin es el règim al que s'ha subscrit? "))
        client_nou = client(nom_intro, cognom1_intro, cognom2_intro, dni_intro, habitacio_intro, tipus_habitacio, nits_intro, entrada_intro, sortida_intro, regim_intro)
        clientela_hotel.introduir_client(client_nou)
    
    elif num==16:
        print("\n\033[1mFarè l'entrada del client: \033[0m")
        #obtenim un dni per a buscar
        dni_buscar = str(input("Introdueixi el seu DNI si us plau: "))
        if clientela_hotel.existeix_client(dni_buscar) != -1:
        #obtenim les variables necesaries per als canvis si el client es trobat
            tipus_habitacio = str(input("Quin tipus d'habitació vol? individual, doble o triple? "))
            nits2 = int(input("Quin numero de nits vol quedar-s'hi al hotel? "))
            data_entrada2 = str(input("Quin dia vosté entrará al hotel? "))
            data_sortida2 = str(input("Quin dia té previst sortir de l'hotel? "))
            regim2 = int(input("Quin règim vol contractar? "))
            num_habitacio = -1
        #depenent del tipus  d'habitació fem servir una llista o una altra
            if tipus_habitacio == "individual":
                num_habitacio = individual.buscar_habitacio_lliure()
                individual.ocupar_habitacio(num_habitacio)
            elif tipus_habitacio == "doble":
                num_habitacio = doble.buscar_habitacio_lliure()
                doble.ocupar_habitacio(num_habitacio)
            elif tipus_habitacio == "triple":
                num_habitacio = triple.buscar_habitacio_lliure()
                triple.ocupar_habitacio(num_habitacio)
        #actualitzem el client amb les variables trobades abans
            client_nou = clientela_hotel.recuperar_client(dni_buscar)
            client_nou.nova_visita_client(num_habitacio, tipus_habitacio, nits2, data_entrada2, data_sortida2, regim2) # type: ignore
            clientela_hotel.actualitzar_client(client_nou)
        #en el cas que el dni es incorrecte printa aquest missatge:
        else:
            print("\n\033[1mNo hi ha cap persona en aquest hotel amb aquest DNI \033[0m")
    elif num==17:
        print("\n\033[1mFarè sortida del client \033[0m")
    #obtenim un dni per a buscar
        dni_buscar=str(input("Si us plau introdueixi el DNI del client que ha de fer la sortida: "))
    #si el client es trobat fem el següent:
        if clientela_hotel.existeix_client(dni_buscar) != -1:
    #canviem les variables al client recuperat amb les del client trobat
            client_recuperat = clientela_hotel.recuperar_client(dni_buscar)
            habitacio=client_recuperat.habitacio # type: ignore
            tipus = client_recuperat.tipus # type: ignore
    #depenent dell tipus d'habitació farem una de les coses següents
            if tipus == "individual":
                individual.alliberar_habitacio(habitacio)
            elif tipus == "doble":
                doble.alliberar_habitacio(habitacio)
            elif tipus == "triple":
                triple.alliberar_habitacio(habitacio)

            client_recuperat.sortida_client() # type: ignore
            clientela_hotel.actualitzar_client(client_recuperat)
    #en el cas que el dni es incorrecte printa aquest missatge:
        else:
            print("\n\033[1mNo hi ha cap persona en aquest hotel amb aquest DNI \033[0m")
    #Ens asegurem de que la persona vol sortir del menú abans de continuar tancant-lo  o si ha cambiat de opinió continuar amb es operacións del menú
    elif num==18:
        print("\n\033[1mImprimiré la factura del client:\033[0m")
        dni_buscar = str(input("Si us plau introdueixi el DNI del client que s'ha de buscar: "))
        if clientela_hotel.existeix_client(dni_buscar) != -1:
            client_recuperat = clientela_hotel.recuperar_client(dni_buscar)
            fitxer = open(client_recuperat.dni + '.txt', 'w') # type: ignore
            fitxer.write("Hotel Alex i Oriol\n")
            fitxer.write("____________________________________________\nFactura")
            fitxer.write("\nNom i cognoms: " + client_recuperat.nom +" "+ client_recuperat.cognom_1 +" "+ client_recuperat.cognom_2 + "\n") # type: ignore
            fitxer.write("Dni: " + client_recuperat.dni + "\n") # type: ignore
            fitxer.write("Habitació:" + str(client_recuperat.habitacio) + "\n") # type: ignore
            fitxer.write("Tipus:" + str(client_recuperat.tipus) + "\n") # type: ignore
            fitxer.write("Nº Nits:" + str(client_recuperat.nits) + "\n") # type: ignore
            fitxer.write("Data entrada: " + client_recuperat.entrada + "\n") # type: ignore
            fitxer.write("Data sortida: " + client_recuperat.sortida) # type: ignore
            print("\n\033[1mS'ha baixat la factura a descarregues\033[0m")
            fitxer.close()
            os.startfile('C:/Users/OVirg/Downloads/' + client_recuperat.dni + '.txt', 'print') # type: ignore
        else:
            print("\n\033[1mNo hi ha cap persona en aquest hotel amb aquest DNI \033[0m")


    elif num==19:
        op = int(input("\033[1mSi esculls la opció de sortir el programa es detindrá i sortirás, segur que vols continuar? si es així premi 1, en cas contrari premi 0 \033[0m"))
        if op == 1:
            break
        else:
            continue
print("\n\033[1mSortint del menú, esperem que hagis tingut una experiència satisfactoria, que pasis un bon dia. \033[0m")
