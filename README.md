**Català:**
# 🐍 Introducció a la Programació Orientada a Objectes en Python

Benvingut/da a aquest repositori. Aquest espai conté una col·lecció de projectes en Python organitzats per directoris que demostren els conceptes fonamentals de la Programació Orientada a Objectes (POO), des de classes senzilles fins a sistemes complets de gestió interactiva.

![Python](https://img.shields.io/badge/python-%233776AB.svg?style=for-the-badge&logo=python&logoColor=white)

## 📂 Projectes inclosos

### 🚗 Gestió cotxes
Aquest directori conté una introducció pràctica a la creació de classes, mètodes i instanciació d'objectes.
* **`vehicles.py`**: Defineix la classe `cotxe` amb els seus atributs principals (marca, model, motor, color, combustible, etc.) i mètodes per actualitzar-ne el color o la quantitat de combustible.
* **`cotxe_test.py`**: Script de proves que instància diversos objectes de tipus `cotxe` (com un Tesla o un Kia) i n'executa els mètodes per comprovar-ne el funcionament.

### 🏫 Gestió institut
Un exemple bàsic de modelatge de dades personals i acadèmiques.
* **`persona.py`**: Defineix la classe `Estudiant` dissenyada per emmagatzemar dades personals (nom, DNI, alçada, pes, nacionalitat) i un mètode formatat per mostrar-les.
* **`gestio_insti.py`**: Implementació simple on es creen diversos usuaris (estudiants) i s'imprimeix la seva informació per pantalla.

### 🏨 Hotel
El projecte més avançat del repositori. Simula un sistema complet de gestió hotelera amb interacció per consola, gestió de llistes i generació de fitxers. 
* **`hotel.py`**: Conté la classe `tipus_habitacions` encarregada de gestionar l'estat (lliure o ocupada) de diferents blocs d'habitacions mitjançant llistes i formatatge de text en negreta per a la consola.
* **`personal.py`**: Defineix la classe `client`, que estructura i emmagatzema tota la informació d'una reserva (DNI, nom, habitació, nits, dates d'entrada i sortida, règim).
* **`clientela.py`**: Classe de gestió (`clientela`) que administra una llista d'objectes `client`. Inclou mètodes propis de bases de dades com afegir, buscar, actualitzar i recuperar perfils de clients.
* **`menu.py`**: L'arxiu principal d'execució. Construeix un menú interactiu i continu (*while loop*) que permet a l'usuari interaccionar amb el sistema: veure la disponibilitat d'habitacions, fer entrades i sortides (*check-in/check-out*) de clients, i fins i tot generar factures exportables en format `.txt`.
* **`prova_hotel.py`**: Entorn de desenvolupament i proves (actualment comentat) usat per testejar i validar la lògica de les classes d'habitacions i clients.

---

## 📜 Llicència
Aquest projecte està sota la llicència GPL-3.0. Ets lliure d'utilitzar, modificar i distribuir aquest codi sempre que mantinguis la mateixa llicència. Consulta el fitxer LICENSE per a més detalls.

---

> **⚠️ PD:** El codi i les interaccions del terminal (menús, *inputs*) estan escrits en **català**. 


<br><br>


**English:**
# 🐍 Introduction to Object-Oriented Programming in Python

Welcome to this repository. This space contains a collection of Python projects organized by directories demonstrating fundamental Object-Oriented Programming (OOP) concepts, ranging from simple classes to comprehensive, interactive management systems.

![Python](https://img.shields.io/badge/python-%233776AB.svg?style=for-the-badge&logo=python&logoColor=white)

## 📂 Included Projects

### 🚗 Gestió cotxes (Car Management)
This directory provides a practical introduction to creating classes, methods, and object instantiation.
* **`vehicles.py`**: Defines the `cotxe` (car) class with core attributes (make, model, engine, color, fuel type, etc.) and methods to update its color or fuel level.
* **`cotxe_test.py`**: A testing script that instantiates several `cotxe` objects (such as a Tesla or a Kia) and executes their methods to verify functionality.

### 🏫 Gestió institut (Institute Management)
A basic example of modeling personal and academic data.
* **`persona.py`**: Defines the `Estudiant` (student) class designed to store personal data (name, ID, height, weight, nationality) alongside a formatted display method.
* **`gestio_insti.py`**: A simple implementation script where various student users are created, and their information is printed to the console.

### 🏨 Hotel
The most advanced project in the repository. It simulates a complete hotel management system featuring console interaction, list management, and file generation. 
* **`hotel.py`**: Contains the `tipus_habitacions` class responsible for tracking the state (free or occupied) of different room blocks using lists and bold text formatting for the console.
* **`personal.py`**: Defines the `client` class, which structures and stores all reservation details (ID, name, room, nights, check-in/out dates, and board type).
* **`clientela.py`**: A management class (`clientela`) that handles a list of `client` objects. It includes database-like methods to add, search, update, and retrieve client profiles.
* **`menu.py`**: The main executable script. It builds a continuous, interactive menu (*while loop*) allowing the user to interact with the system: check room availability, perform check-ins and check-outs, and even generate exportable invoices in `.txt` format.
* **`prova_hotel.py`**: A development and testing environment (mostly commented out) used to test and validate the internal logic of the room and client classes.

---

## 📜  License
This project is under the GPL-3.0 license. You are free to use, modify, and distribute this code as long as you maintain the same license. See the LICENSE file for more details.

---

> **⚠️ PS:** The code and terminal interactions (menus, inputs) are written in **Catalan**.