class usuario:
    def __init__(self, nombre, edad, dni):
        self.nombre = nombre
        self.edad = edad
        self.dni = dni

    def getNombre(self):
        return self.nombre
    def getEdad(self):
        return self.edad
    def getDNI(self):
        return self.dni

    def SetNombre(self, nombre):
        self.nombre = nombre
    def SetEdad(self, edad):
        self.edad = edad
    def SetDNI(self, dni):
        self.dni = dni

    def mostrar_datos(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")
        print(f"DNI: {self.dni}")


class cliente(usuario):
    def __init__(self, nombre, edad, dni):
        super().__init__(nombre, edad, dni)
        self.reserva = None

    def getReserva(self):
        return self.reserva
    
    def SetReserva(self, reserva):
        self.reserva = reserva
    
    def mostrar_datos(self):
        super().mostrar_datos()
        print(f"Reserva: {self.reserva}")


horarios = ["7:00", "8:00", "9:00", "10:00", "11:00", "12:00", "13:00", "14:00", "15:00", "16:00", "17:00", "18:00", "19:00", "20:00", "21:00", "22:00", "23:00"]

def mostrar_horarios():
    print("\nHorarios disponibles:")
    for i, horario in enumerate(horarios):
        print(f"{i + 1}. {horario}")

def seleccionar_horario():
    while True:
        try:
            seleccion = int(input("Seleccione un horario (1-17): ")) - 1
            if seleccion < 0 or seleccion >= len(horarios):
                raise ValueError("Selección fuera de rango.")
            horario_elegido = horarios[seleccion]
            del horarios[seleccion]  # Eliminar después de verificar
            return horario_elegido
        except (ValueError, IndexError) as e:
            print(f"Error: {e}. Intente nuevamente.")

def main():
    print("Bienvenido al sistema de reservas.")
    nombre = input("Ingrese su nombre: ")
    edad = int(input("Ingrese su edad: "))
    dni = input("Ingrese su DNI: ")

    cliente1 = cliente(nombre, edad, dni)
    
    while True:
        mostrar_horarios()
        horario_elegido = seleccionar_horario()
        cliente1.SetReserva(horario_elegido)
        print(f"Reserva confirmada para {cliente1.getNombre()} a las {cliente1.getReserva()}")
        

        continuar = input("¿Desea realizar otra reserva? (s/n): ").lower()
        if continuar != 's':
            break
    print("Gracias por utilizar nuestro sistema de reservas.")

main()
