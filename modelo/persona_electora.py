class PersonaElectora:
    def __init__(self, cedula, nombre, provincia, canton, distrito, centro_votacion):
        self.set_cedula(cedula)
        self.set_nombre(nombre)
        self.set_provincia(provincia)
        self.set_canton(canton)
        self.set_distrito(distrito)
        self.set_centro_votacion(centro_votacion)

    def set_cedula(self, cedula):
        self.__cedula = cedula

    def get_cedula(self):
        return self.__cedula

    def set_nombre(self, nombre):
        self.__nombre = nombre

    def get_nombre(self):
        return self.__nombre

    def set_provincia(self, provincia):
        self.__provincia = provincia

    def get_provincia(self):
        return self.__provincia

    def set_canton(self, canton):
        self.__canton = canton

    def get_canton(self):
        return self.__canton

    def set_distrito(self, distrito):
        self.__distrito = distrito

    def get_distrito(self):
        return self.__distrito

    def set_centro_votacion(self, centro_votacion):
        self.__centro_votacion = centro_votacion

    def get_centro_votacion(self):
        return self.__centro_votacion

    # Devuelve la persona en el mismo formato de una línea de electores.txt
    def to_string(self):
        return (f"{self.get_cedula()},{self.get_nombre()},{self.get_provincia()},"
                f"{self.get_canton()},{self.get_distrito()},{self.get_centro_votacion()}")