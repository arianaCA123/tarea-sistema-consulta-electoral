class RegistroElectoral:
    def __init__(self):
        self.__electores = []

    def agregar_elector(self, elector):
        self.__electores.append(elector)

    def buscar_por_cedula(self, cedula):
        for elector in self.__electores:
            if elector.get_cedula() == cedula:
                return elector
        return None

    def buscar_por_cedula_existe(self, cedula):
        return self.buscar_por_cedula(cedula) != None

    # Busca nombres completos o parciales, sin importar mayúsculas
    def buscar_por_nombre(self, nombre):
        resultados = []
        for elector in self.__electores:
            if nombre.lower() in elector.get_nombre().lower():
                resultados.append(elector)
        return resultados

    # Si el cantón o el distrito vienen vacíos, no se usan para filtrar
    def buscar_por_ubicacion(self, provincia, canton, distrito):
        resultados = []
        for elector in self.__electores:
            if elector.get_provincia() != provincia:
                continue
            if canton != "" and elector.get_canton() != canton:
                continue
            if distrito != "" and elector.get_distrito() != distrito:
                continue
            resultados.append(elector)
        return resultados

    def obtener_total_electores(self):
        return len(self.__electores)

    # Cuenta cuántos electores hay en cada provincia, cantón y distrito
    def obtener_estadisticas(self):
        por_provincia = {}
        por_canton = {}
        por_distrito = {}

        for elector in self.__electores:
            provincia = elector.get_provincia()
            canton = provincia + " - " + elector.get_canton()
            distrito = canton + " - " + elector.get_distrito()

            por_provincia[provincia] = por_provincia.get(provincia, 0) + 1
            por_canton[canton] = por_canton.get(canton, 0) + 1
            por_distrito[distrito] = por_distrito.get(distrito, 0) + 1

        return {"provincia": por_provincia, "canton": por_canton, "distrito": por_distrito}

    # ===== Métodos extra para llenar los Combobox =====
    def obtener_provincias(self):
        provincias = []
        for elector in self.__electores:
            if elector.get_provincia() not in provincias:
                provincias.append(elector.get_provincia())
        provincias.sort()
        return provincias

    def obtener_cantones(self, provincia):
        cantones = []
        for elector in self.__electores:
            if elector.get_provincia() == provincia and elector.get_canton() not in cantones:
                cantones.append(elector.get_canton())
        cantones.sort()
        return cantones

    def obtener_distritos(self, provincia, canton):
        distritos = []
        for elector in self.__electores:
            if (elector.get_provincia() == provincia and elector.get_canton() == canton
                    and elector.get_distrito() not in distritos):
                distritos.append(elector.get_distrito())
        distritos.sort()
        return distritos