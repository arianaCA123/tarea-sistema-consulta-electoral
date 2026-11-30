from modelo.persona_electora import PersonaElectora


class ControladorElectoral:
    def __init__(self, registro_electoral, archivo_electoral, vista):
        self.__registro_electoral = registro_electoral
        self.__archivo_electoral = archivo_electoral
        self.__vista = vista

        self.__vista.configurar_eventos(
            self.consultar_por_cedula,
            self.consultar_por_nombre,
            self.consultar_por_ubicacion,
            self.agregar_elector,
            self.consultar_estadisticas,
            self.limpiar,
            self.cambiar_provincia,
            self.cambiar_canton
        )

    def iniciar_sistema(self):
        # 1. Si el archivo no existe, se crea y se avisa
        if self.__archivo_electoral.existe_archivo() == False:
            if self.__archivo_electoral.crear_archivo() == True:
                self.__vista.mostrar_mensaje("No se encontró el archivo de electores.\n"
                                             "Se creó un archivo nuevo vacío.")
            else:
                self.__vista.mostrar_error("No se encontró el archivo de electores "
                                           "y tampoco se pudo crear.")

        # 2. Se cargan los electores del archivo a la lista en memoria
        electores = self.__archivo_electoral.cargar_electores()
        if electores == None:
            self.__vista.mostrar_error("No se pudo leer el archivo de electores.")
        else:
            for elector in electores:
                self.__registro_electoral.agregar_elector(elector)

        # 3. Se llenan los combos de provincia y se muestra la ventana
        self.__vista.cargar_provincias(self.__registro_electoral.obtener_provincias())
        self.__vista.iniciar()

    def consultar_por_cedula(self):
        cedula = self.__vista.obtener_cedula().strip()

        if cedula == "":
            self.__vista.mostrar_error("Ingrese una cédula para consultar.")
        else:
            elector = self.__registro_electoral.buscar_por_cedula(cedula)
            if elector == None:
                self.__vista.mostrar_resultados([])
                self.__vista.mostrar_mensaje("No existe un elector con la cédula " + cedula + ".")
            else:
                self.__vista.mostrar_resultados([elector])

    def consultar_por_nombre(self):
        nombre = self.__vista.obtener_nombre().strip()

        if nombre == "":
            self.__vista.mostrar_error("Ingrese un nombre o una parte del nombre.")
        else:
            resultados = self.__registro_electoral.buscar_por_nombre(nombre)
            self.__vista.mostrar_resultados(resultados)
            if len(resultados) == 0:
                self.__vista.mostrar_mensaje("No hay electores que coincidan con \"" + nombre + "\".")

    def consultar_por_ubicacion(self):
        provincia = self.__vista.obtener_provincia()
        canton = self.__vista.obtener_canton()
        distrito = self.__vista.obtener_distrito()

        if provincia == "":
            self.__vista.mostrar_error("Seleccione al menos la provincia.")
        else:
            resultados = self.__registro_electoral.buscar_por_ubicacion(provincia, canton, distrito)
            self.__vista.mostrar_resultados(resultados)
            if len(resultados) == 0:
                self.__vista.mostrar_mensaje("No hay electores en esa ubicación.")

    # Combos encadenados: provincia -> cantones -> distritos
    def cambiar_provincia(self, evento=None):
        provincia = self.__vista.obtener_provincia()
        self.__vista.cargar_cantones(self.__registro_electoral.obtener_cantones(provincia))
        self.__vista.cargar_distritos([])

    def cambiar_canton(self, evento=None):
        provincia = self.__vista.obtener_provincia()
        canton = self.__vista.obtener_canton()
        self.__vista.cargar_distritos(self.__registro_electoral.obtener_distritos(provincia, canton))

    def agregar_elector(self):
        datos = self.__vista.obtener_formulario()
        cedula = datos[0].strip()
        nombre = datos[1].strip()
        provincia = datos[2].strip()
        canton = datos[3].strip()
        distrito = datos[4].strip()
        centro = datos[5].strip()

        # ===== Validaciones =====
        if cedula == "" or nombre == "" or provincia == "" or canton == "" or distrito == "" or centro == "":
            self.__vista.mostrar_error("Todos los campos del formulario son obligatorios.")
        elif cedula.isdigit() == False or len(cedula) != 9:
            self.__vista.mostrar_error("La cédula debe tener exactamente 9 dígitos, sin guiones ni espacios.")
        elif self.__solo_letras(nombre) == False:
            self.__vista.mostrar_error("El nombre solo puede tener letras y espacios.")
        elif "," in canton or "," in distrito or "," in centro:
            self.__vista.mostrar_error("Los campos no pueden tener comas, porque la coma separa los datos en el archivo.")
        elif self.__registro_electoral.buscar_por_cedula_existe(cedula) == True:
            self.__vista.mostrar_error("Ya existe un elector registrado con la cédula " + cedula + ".")
        else:
            elector = PersonaElectora(cedula, nombre, provincia, canton, distrito, centro)

            if self.__archivo_electoral.guardar_elector(elector) == True:
                self.__registro_electoral.agregar_elector(elector)
                self.__vista.cargar_provincias(self.__registro_electoral.obtener_provincias())
                self.__vista.limpiar_formulario()
                self.__vista.mostrar_resultados([elector])
                self.__vista.mostrar_mensaje("Elector registrado y guardado correctamente.")
            else:
                self.__vista.mostrar_error("No se pudo guardar el elector en el archivo.")

    def consultar_estadisticas(self):
        total = self.__registro_electoral.obtener_total_electores()
        estadisticas = self.__registro_electoral.obtener_estadisticas()
        self.__vista.mostrar_estadisticas(total, estadisticas)

    def limpiar(self):
        self.__vista.limpiar()

    # Revisa que el nombre tenga solo letras (con tildes) y espacios
    def __solo_letras(self, texto):
        for letra in texto:
            if letra.isalpha() == False and letra != " ":
                return False
        return True