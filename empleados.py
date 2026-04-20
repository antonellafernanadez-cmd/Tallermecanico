class Empleados():
    def __init__(self, nombre, apellido, dni, especialidad):
        self.nombre= nombre
        self.apellido= apellido
        self.dni= dni
        self.especialidad= especialidad
    
    def RealizarTarea(self, tarea):
        print(tarea)
    
class ElectricistaAutomotor(Empleados):
    def __init__(self, matricula, nombre, apellido, dni, especialidad):
        super().__init__(nombre, apellido, dni, especialidad)
        self.matricula= matricula

    def RevisarComputadora(self):
        print("Revisando computadora")
    def RepararCables(self):
        print("Reparando cables")
    def Balancear(self):
        print("Balanceando vehículo")

class Mecanico(Empleados):
    def __init__(self, titulo, nombre, apellido, dni, especialidad)
        super().__init__(nombre, apellido, dni, especialidad)
        self.titulo= titulo
    
    def RepararFrenos(self):
        print("Reparando frenos")
    def RepararMotor(self):
        print("Reparar motor")
    def RealizarService(self):
        print("Reaizando seervice")

electricista1=ElectricistaAutomotor("EA-2458", "Carlos", "Gómez", "12345678", "Sistemas de arranque y carga")
mecanico1= Mecanico("Técnico mecánico automotor", "Sergio", "Fernandez","34567890", "Reparación de motores" )