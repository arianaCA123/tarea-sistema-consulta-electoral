import os

from modelo.persona_electora import PersonaElectora


class ArchivoElectoral:
    def __init__(self, nombre_archivo):
        self.__nombre_archivo = nombre_archivo

    def get_nombre_archivo(self):
        return self.__nombre_archivo

    def existe_archivo(self):
        return os.path.exists(self.__nombre_archivo)

    # Crea el archivo vacío (y la carpeta datos/ si tampoco existe)
    def crear_archivo(self):
        try:
            carpeta = os.path.dirname(self.__nombre_archivo)
            if carpeta != "":
                os.makedirs(carpeta, exist_ok=True)
            with open(self.__nombre_archivo, "w", encoding="utf-8"):
                pass
            return True
        except OSError:
            return False

    # Lee cada línea, la separa por comas y crea un objeto PersonaElectora.
    # Devuelve la lista de electores, o None si no se pudo leer el archivo.
    def cargar_electores(self):
        electores = []
        try:
            with open(self.__nombre_archivo, "r", encoding="utf-8") as archivo:
                for linea in archivo:
                    linea = linea.strip()
                    if linea == "":
                        continue

                    datos = linea.split(",")
                    if len(datos) != 6:
                        continue  # línea con formato incorrecto: se ignora

                    elector = PersonaElectora(datos[0].strip(), datos[1].strip(), datos[2].strip(),
                                              datos[3].strip(), datos[4].strip(), datos[5].strip())
                    electores.append(elector)
            return electores
        except OSError:
            return None

    # Agrega el elector como una línea nueva al final del archivo (modo "a")
    def guardar_elector(self, elector):
        try:
            with open(self.__nombre_archivo, "r", encoding="utf-8") as archivo:
                contenido = archivo.read()

            with open(self.__nombre_archivo, "a", encoding="utf-8") as archivo:
                if contenido != "" and not contenido.endswith("\n"):
                    archivo.write("\n")
                archivo.write(elector.to_string() + "\n")
            return True
        except OSError:
            return False