import tkinter as tk
from tkinter import ttk, messagebox

PROVINCIAS = ["San José", "Alajuela", "Cartago", "Heredia", "Guanacaste", "Puntarenas", "Limón"]


class VistaElectoral:
    def __init__(self):
        # ===== PARTE 1: ventana =====
        self.__ventana = tk.Tk()
        self.__ventana.title("Sistema de Consulta Electoral")
        self.__ventana.geometry("1000x650")
        self.__ventana.resizable(False, False)

        tk.Label(self.__ventana, text="Sistema de Consulta Electoral",
                 font=("Arial", 16, "bold")).place(x=300, y=10, width=400, height=30)

        # ===== PARTE 2: consulta por cédula =====
        marco_cedula = tk.LabelFrame(self.__ventana, text="Consultar por cédula")
        marco_cedula.place(x=20, y=50, width=470, height=65)

        tk.Label(marco_cedula, text="Cédula:").place(x=10, y=8)
        self.__entrada_cedula = tk.Entry(marco_cedula)
        self.__entrada_cedula.place(x=90, y=8, width=230)
        self.__boton_cedula = tk.Button(marco_cedula, text="Consultar")
        self.__boton_cedula.place(x=340, y=4, width=110, height=28)

        # ===== PARTE 3: consulta por nombre =====
        marco_nombre = tk.LabelFrame(self.__ventana, text="Consultar por nombre")
        marco_nombre.place(x=20, y=125, width=470, height=65)

        tk.Label(marco_nombre, text="Nombre:").place(x=10, y=8)
        self.__entrada_nombre = tk.Entry(marco_nombre)
        self.__entrada_nombre.place(x=90, y=8, width=230)
        self.__boton_nombre = tk.Button(marco_nombre, text="Consultar")
        self.__boton_nombre.place(x=340, y=4, width=110, height=28)

        # ===== PARTE 4: consulta por ubicación (Combobox encadenados) =====
        marco_ubicacion = tk.LabelFrame(self.__ventana, text="Consultar por ubicación")
        marco_ubicacion.place(x=20, y=200, width=470, height=130)

        tk.Label(marco_ubicacion, text="Provincia:").place(x=10, y=8)
        self.__combo_provincia = ttk.Combobox(marco_ubicacion, state="readonly")
        self.__combo_provincia.place(x=90, y=8, width=230)

        tk.Label(marco_ubicacion, text="Cantón:").place(x=10, y=40)
        self.__combo_canton = ttk.Combobox(marco_ubicacion, state="readonly")
        self.__combo_canton.place(x=90, y=40, width=230)

        tk.Label(marco_ubicacion, text="Distrito:").place(x=10, y=72)
        self.__combo_distrito = ttk.Combobox(marco_ubicacion, state="readonly")
        self.__combo_distrito.place(x=90, y=72, width=230)

        self.__boton_ubicacion = tk.Button(marco_ubicacion, text="Consultar")
        self.__boton_ubicacion.place(x=340, y=68, width=110, height=28)

        # ===== PARTE 5: formulario para registrar un elector =====
        marco_registro = tk.LabelFrame(self.__ventana, text="Registrar nuevo elector")
        marco_registro.place(x=510, y=50, width=470, height=280)

        tk.Label(marco_registro, text="Cédula:").place(x=10, y=8)
        self.__form_cedula = tk.Entry(marco_registro)
        self.__form_cedula.place(x=150, y=8, width=300)

        tk.Label(marco_registro, text="Nombre completo:").place(x=10, y=40)
        self.__form_nombre = tk.Entry(marco_registro)
        self.__form_nombre.place(x=150, y=40, width=300)

        tk.Label(marco_registro, text="Provincia:").place(x=10, y=72)
        self.__form_provincia = ttk.Combobox(marco_registro, values=PROVINCIAS, state="readonly")
        self.__form_provincia.place(x=150, y=72, width=300)

        tk.Label(marco_registro, text="Cantón:").place(x=10, y=104)
        self.__form_canton = tk.Entry(marco_registro)
        self.__form_canton.place(x=150, y=104, width=300)

        tk.Label(marco_registro, text="Distrito:").place(x=10, y=136)
        self.__form_distrito = tk.Entry(marco_registro)
        self.__form_distrito.place(x=150, y=136, width=300)

        tk.Label(marco_registro, text="Centro de votación:").place(x=10, y=168)
        self.__form_centro = tk.Entry(marco_registro)
        self.__form_centro.place(x=150, y=168, width=300)

        self.__boton_guardar = tk.Button(marco_registro, text="Guardar elector")
        self.__boton_guardar.place(x=150, y=210, width=150, height=32)

        # ===== PARTE 6: tabla de resultados (Treeview) =====
        marco_resultados = tk.LabelFrame(self.__ventana, text="Resultados")
        marco_resultados.place(x=20, y=340, width=960, height=240)

        columnas = ("cedula", "nombre", "provincia", "canton", "distrito", "centro")
        self.__tabla = ttk.Treeview(marco_resultados, columns=columnas, show="headings")

        self.__tabla.heading("cedula", text="Cédula")
        self.__tabla.heading("nombre", text="Nombre")
        self.__tabla.heading("provincia", text="Provincia")
        self.__tabla.heading("canton", text="Cantón")
        self.__tabla.heading("distrito", text="Distrito")
        self.__tabla.heading("centro", text="Centro de votación")

        self.__tabla.column("cedula", width=95)
        self.__tabla.column("nombre", width=230)
        self.__tabla.column("provincia", width=100)
        self.__tabla.column("canton", width=110)
        self.__tabla.column("distrito", width=130)
        self.__tabla.column("centro", width=250)

        self.__tabla.place(x=10, y=5, width=920, height=205)

        barra = ttk.Scrollbar(marco_resultados, orient="vertical", command=self.__tabla.yview)
        barra.place(x=930, y=5, width=18, height=205)
        self.__tabla.config(yscrollcommand=barra.set)

        # ===== PARTE 7: botones de abajo =====
        self.__boton_estadisticas = tk.Button(self.__ventana, text="Ver estadísticas")
        self.__boton_estadisticas.place(x=300, y=595, width=180, height=35)

        self.__boton_limpiar = tk.Button(self.__ventana, text="Limpiar")
        self.__boton_limpiar.place(x=520, y=595, width=180, height=35)

        self.__entrada_cedula.focus()

    # ===== PARTE 8: conectar los eventos =====
    def configurar_eventos(self, consultar_cedula, consultar_nombre, consultar_ubicacion,
                           agregar_elector, consultar_estadisticas, limpiar,
                           cambiar_provincia, cambiar_canton):
        self.__boton_cedula.config(command=consultar_cedula)
        self.__boton_nombre.config(command=consultar_nombre)
        self.__boton_ubicacion.config(command=consultar_ubicacion)
        self.__boton_guardar.config(command=agregar_elector)
        self.__boton_estadisticas.config(command=consultar_estadisticas)
        self.__boton_limpiar.config(command=limpiar)

        # Cuando el usuario elige una opción en el combo, se llama al controlador
        self.__combo_provincia.bind("<<ComboboxSelected>>", cambiar_provincia)
        self.__combo_canton.bind("<<ComboboxSelected>>", cambiar_canton)

    # ===== PARTE 9: leer datos =====
    def obtener_cedula(self):
        return self.__entrada_cedula.get()

    def obtener_nombre(self):
        return self.__entrada_nombre.get()

    def obtener_provincia(self):
        return self.__combo_provincia.get()

    def obtener_canton(self):
        return self.__combo_canton.get()

    def obtener_distrito(self):
        return self.__combo_distrito.get()

    def obtener_formulario(self):
        return [self.__form_cedula.get(), self.__form_nombre.get(), self.__form_provincia.get(),
                self.__form_canton.get(), self.__form_distrito.get(), self.__form_centro.get()]

    # ===== PARTE 10: llenar los combos =====
    def cargar_provincias(self, provincias):
        self.__combo_provincia["values"] = provincias

    def cargar_cantones(self, cantones):
        self.__combo_canton["values"] = cantones
        self.__combo_canton.set("")

    def cargar_distritos(self, distritos):
        self.__combo_distrito["values"] = distritos
        self.__combo_distrito.set("")

    # ===== PARTE 11: mostrar datos =====
    def mostrar_resultados(self, electores):
        # Primero se borran las filas anteriores de la tabla
        for fila in self.__tabla.get_children():
            self.__tabla.delete(fila)

        for elector in electores:
            self.__tabla.insert("", tk.END, values=(elector.get_cedula(), elector.get_nombre(),
                                                    elector.get_provincia(), elector.get_canton(),
                                                    elector.get_distrito(), elector.get_centro_votacion()))

    def mostrar_estadisticas(self, total, estadisticas):
        ventana_estadisticas = tk.Toplevel(self.__ventana)
        ventana_estadisticas.title("Estadísticas")
        ventana_estadisticas.geometry("520x420")
        ventana_estadisticas.resizable(False, False)

        tk.Label(ventana_estadisticas, text=f"Total de electores: {total}",
                 font=("Arial", 12, "bold")).place(x=20, y=10)

        tabla = ttk.Treeview(ventana_estadisticas, columns=("nivel", "ubicacion", "cantidad"), show="headings")
        tabla.heading("nivel", text="Nivel")
        tabla.heading("ubicacion", text="Ubicación")
        tabla.heading("cantidad", text="Cantidad")
        tabla.column("nivel", width=80)
        tabla.column("ubicacion", width=300)
        tabla.column("cantidad", width=80, anchor="center")
        tabla.place(x=20, y=45, width=460, height=350)

        barra = ttk.Scrollbar(ventana_estadisticas, orient="vertical", command=tabla.yview)
        barra.place(x=480, y=45, width=18, height=350)
        tabla.config(yscrollcommand=barra.set)

        for provincia, cantidad in sorted(estadisticas["provincia"].items()):
            tabla.insert("", tk.END, values=("Provincia", provincia, cantidad))
        for canton, cantidad in sorted(estadisticas["canton"].items()):
            tabla.insert("", tk.END, values=("Cantón", canton, cantidad))
        for distrito, cantidad in sorted(estadisticas["distrito"].items()):
            tabla.insert("", tk.END, values=("Distrito", distrito, cantidad))

    def mostrar_mensaje(self, mensaje):
        messagebox.showinfo("Información", mensaje)

    def mostrar_error(self, mensaje):
        messagebox.showerror("Error", mensaje)

    # ===== PARTE 12: limpiar e iniciar =====
    def limpiar(self):
        self.__entrada_cedula.delete(0, tk.END)
        self.__entrada_nombre.delete(0, tk.END)
        self.__combo_provincia.set("")
        self.cargar_cantones([])
        self.cargar_distritos([])
        self.mostrar_resultados([])
        self.__entrada_cedula.focus()

    def limpiar_formulario(self):
        self.__form_cedula.delete(0, tk.END)
        self.__form_nombre.delete(0, tk.END)
        self.__form_provincia.set("")
        self.__form_canton.delete(0, tk.END)
        self.__form_distrito.delete(0, tk.END)
        self.__form_centro.delete(0, tk.END)

    def iniciar(self):
        self.__ventana.mainloop()