# Sistema de Consulta Electoral

Aplicación de escritorio en Python que permite consultar información electoral de personas inscritas en un padrón, mediante una interfaz gráfica hecha con Tkinter. Los datos se guardan en un archivo de texto, por lo que permanecen disponibles después de cerrar y volver a abrir la aplicación.

Proyecto desarrollado para el curso **IF0004 Desarrollo de Software II**, Universidad de Costa Rica, II ciclo 2026 (Tarea #1).

## Descripción

El sistema toma como referencia la información del Padrón Nacional Electoral que publica el Tribunal Supremo de Elecciones (TSE) de Costa Rica. Para fines académicos, utiliza registros ficticios con nombres reales de provincias, cantones y distritos.

Al iniciar, la aplicación lee el archivo `datos/electores.txt`, carga los registros en una lista de objetos y permite:

- **Consultar por cédula:** muestra los datos de la persona electora y su ubicación, o un mensaje si la cédula no existe.
- **Consultar por nombre:** acepta el nombre completo o solo una parte, sin importar mayúsculas o minúsculas.
- **Consultar por ubicación:** mediante tres Combobox encadenados (provincia → cantón → distrito).
- **Ver los resultados en una tabla** (`Treeview`) con cédula, nombre, provincia, cantón, distrito y centro de votación.
- **Registrar un nuevo elector de prueba**, que se agrega a la lista en memoria y se guarda en el archivo.
- **Consultar estadísticas:** total de electores y cantidad por provincia, cantón y distrito.
- **Limpiar** los campos de búsqueda y los resultados.

### Validaciones

Antes de registrar un elector, el sistema verifica que:

- Todos los campos del formulario tengan información.
- La cédula tenga exactamente 9 dígitos.
- El nombre contenga solo letras y espacios.
- Ningún campo contenga comas, porque la coma separa los datos en el archivo.
- La cédula no esté registrada previamente.

Las operaciones de lectura y escritura del archivo están protegidas con manejo de excepciones. Si el archivo no existe al iniciar, el sistema lo crea y se lo informa al usuario.

## Arquitectura

El proyecto aplica programación orientada a objetos y separa las responsabilidades en modelo, vista, controlador y persistencia:

| Clase | Archivo | Responsabilidad |
| --- | --- | --- |
| `PersonaElectora` | `modelo/persona_electora.py` | Representa a una persona inscrita en el padrón. |
| `RegistroElectoral` | `modelo/registro_electoral.py` | Administra la lista de electores, las búsquedas y las estadísticas. |
| `ArchivoElectoral` | `persistencia/archivo_electoral.py` | Crea, lee y escribe el archivo `electores.txt`. |
| `ControladorElectoral` | `controlador/controlador_electoral.py` | Coordina la vista, el registro y el archivo, y realiza las validaciones. |
| `VistaElectoral` | `vista/vista_electoral.py` | Construye y administra la interfaz gráfica con Tkinter. |

### Estructura de carpetas

```
SistemaConsultaElectoral/
├── main.py
├── README.md
├── modelo/
│   ├── persona_electora.py
│   └── registro_electoral.py
├── persistencia/
│   └── archivo_electoral.py
├── controlador/
│   └── controlador_electoral.py
├── vista/
│   └── vista_electoral.py
├── datos/
│   └── electores.txt
└── capturas/
    ├── ventana_principal.png
    └── estadisticas.png
```

### Formato del archivo `electores.txt`

Cada línea representa un registro y los atributos están separados por una coma:

```
cedula,nombre,provincia,canton,distrito,centro_votacion
601230456,Carlos Alberto Rodríguez Mora,Puntarenas,Esparza,Espíritu Santo,Escuela Arturo Torres
```

## Requisitos y ejecución

- Python 3 (Tkinter viene incluido en la instalación estándar).
- No requiere bases de datos ni librerías externas.

Para ejecutar la aplicación, abra `main.py` (por ejemplo en Thonny) y ejecútelo, o desde la terminal:

```
python main.py
```

## Colaboradores

| Nombre | Carné |
|---|---|
| Ariana Carrillo Azofeifa | C5D753 |
| Michelle Hernández | C4I585 |
| Carlos Alvarado | C30348 |

## Imágenes del proyecto

Se adjuntan imágenes del proyecto en funcionamiento.

**Ventana principal:** consultas, formulario de registro y tabla de resultados.

![Ventana principal](capturas/ventana_principal.png)

**Estadísticas:** total de electores y cantidad por provincia, cantón y distrito.

![Estadísticas](capturas/estadisticas.png)
