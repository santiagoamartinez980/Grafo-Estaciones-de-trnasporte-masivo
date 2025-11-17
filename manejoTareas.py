class Tarea():
    def __init__(self, palabraClave, actividad, estado,):
        self._palabraClave = palabraClave
        self._actividad = actividad
        self._estado = estado
    
    #getters 

    def getPalabraClave(self):
        return self._palabraClave
    
    def getActividad(self):
        return self._actividad
    
    def getEstado (self):
        return self._estado
    
    # setters

    def setPalabraClave(self, palabraClave):
        self._palabraClave = palabraClave

    def setActividad(self, actividad):
        self._actividad = actividad

    def setEstado(self, estado):
        self._estado = estado

    # definimos el diccionario

    listaTareas = {}
    

    #metodos

    def agregarTarea(self):
        self.listaTareas [self.getPalabraClave()] = [self.getActividad(), self.getEstado()]
        print("tarea agregada")    
        print(self.listaTareas)
    
    def eliminarTarea(self):
      pass

miobjeto = Tarea("h", "h","g")
    miobjeto.agregarTarea  
        