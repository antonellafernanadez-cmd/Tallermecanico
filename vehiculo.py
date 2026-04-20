class Vehiculo:
    def __init__(self, matricula, color, marca, modelo):
        self.matricula=matricula
        self.color=color
        self.marca=marca
        self.modelo=modelo
    def encender (self):
        return f"El vehiculo {self.marca} de color {self.color} con patente {self.matricula} enciende con normalidad"
    def avanzar (self):
        return f"El vehiculo {self.marca} de color {self.color} con patente {self.matricula} avanza cuando ingresa y se retira del taller"
Vehiculo_uno = Vehiculo ("Blanco","Peugeot","AG642GQ")
print(Vehiculo_uno.encender())
print(Vehiculo_uno.avanzar())
Vehiculo_dos = Vehiculo ("Rojo","Onix","AH842LK")
print(Vehiculo_dos.encender())
print(Vehiculo_dos.avanzar())
Vehiculo_tres = Vehiculo ("Gris","Cronos","AF548UV")
print(Vehiculo_tres.encender())
print(Vehiculo_tres.avanzar())   

#clase hijo
class Auto (Vehiculo):
    def __init__(self, color, marca, matricula, cantidadpuertas):
        super().__init__(color, marca,matricula, cantidadpuertas)
        self.cantidadpuertas = cantidadpuertas
    def abrirbaul (self):
        return f"El auto {self.marca} de color {self.color} con patente {self.matricula} abre el baúl con normalidad"
    def acelerar (self):
        return f"El auto {self.marca} de color {self.color} con patente {self.matricula} acelera con normalidad cuando se hace la prueba de arranque"
    def frenar (self):
        return f"El auto {self.marca} de color {self.color} con patente {self.matricula} frena con normalidad cuando se hace la prueba"
auto_uno = Auto ("Blanco","Peugeot","AG642GQ")
print(auto_uno.abrirbaul())
print(auto_uno.acelerar())
print(auto_uno.frenar())
auto_dos = Auto ("Rojo","Onix","AH842LK")
print(auto_dos.abrirbaul())
print(auto_dos.acelerar())
print(auto_dos.frenar())
auto_tres = Auto ("Gris","Cronos","AF548UV")
print(auto_tres.abrirbaul())
print(auto_tres.acelerar())
print(auto_tres.frenar())
    
#clase hijo
class Moto (Vehiculo):
    def __init__(self, color, marca, matricula, cilindrada):
        super().__init__(color, marca,matricula)
        self.cilindrada = cilindrada
    def acelerar (self):
            return f"La moto {self.marca} de color {self.color} con patente {self.matricula} de {self.cilindrada} cilindrada, acelera con normalidad cuando se le realiza la prueba"
    def frenar (self):
            return f"La moto {self.marca} de color {self.color} con patente {self.matricula} de {self.cilindrada} cilindrada, frena con normalidad cuando se le realiza la prueba"
    def ponerpata (self):
        return f"La moto {self.marca} de color {self.color} con patente {self.matricula} de {self.cilindrada} cilindrada, funciona su pata con normalidad"
Moto_uno = Moto ("Negra","Honda","AFF698",150)
print(Moto_uno.acelerar())
print(Moto_uno.frenar())
print(Moto_uno.ponerpata())
Moto_dos = Moto ("Rojo","yamaha","NHY257",120)
print(Moto_dos.acelerar())
print(Moto_dos.frenar())
print(Moto_dos.ponerpata())

#clase hijo
class Camioneta (Vehiculo):
    def __init__(self, color, marca, matricula, cajaabierta):
        super().__init__(color, marca,matricula)
        self.cajaabierta = cajaabierta
    def acelerar (self):
            return f"La camioneta {self.marca} de color {self.color} con patente {self.matricula} de {self.cajaabierta}, acelera con normalidad cuando se le realiza la prueba"
    def frenar (self):
            return f"La camioneta {self.marca} de color {self.color} con patente {self.matricula} de {self.cajaabierta}, frena con normalidad cuando se le realiza la prueba"

Camioneta_uno = Camioneta ("Gris","Toyota","AH582NJ ", "caja abierta")
print(Camioneta_uno.acelerar())
print(Camioneta_uno.frenar())
Camioneta_dos = Camioneta ("Blanca","Ford","NHY257", "cajacerrada")
print(Camioneta_dos.acelerar())
print(Camioneta_dos.frenar())
