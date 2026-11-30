import os

from modelo.registro_electoral import RegistroElectoral
from persistencia.archivo_electoral import ArchivoElectoral
from vista.vista_electoral import VistaElectoral
from controlador.controlador_electoral import ControladorElectoral


def main():
    # Ruta de datos/electores.txt a partir de la carpeta donde está main.py
    carpeta = os.path.dirname(os.path.abspath(__file__))
    ruta_archivo = os.path.join(carpeta, "datos", "electores.txt")

    registro = RegistroElectoral()
    archivo = ArchivoElectoral(ruta_archivo)
    vista = VistaElectoral()
    controlador = ControladorElectoral(registro, archivo, vista)
    controlador.iniciar_sistema()


if __name__ == "__main__":
    main()