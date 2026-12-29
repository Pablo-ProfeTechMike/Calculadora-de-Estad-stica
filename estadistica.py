import tkinter as tk
from tkinter import ttk
import statistics
import re

class EstadisticasApp:
    def __init__(self, root):
        """Inicializa la ventana principal y los componentes de la interfaz."""
        self.root = root
        self.root.title("Calculadora de Estadísticas")
        self.root.geometry("420x360")
        self.root.resizable(False, False)
        
      # Configuración de colores y estilo moderno
        self.bg_color = "#f4f6f9"
        self.card_color = "#ffffff"
        self.accent_color = "#4a90e2"
        self.text_color = "#333333"
        
        self.root.configure(bg=self.bg_color)

        # Guardar referencia en self y aplicarlo a self.root
        try:
         self.icono = tk.PhotoImage(file="images/Estadistca.png")
         self.root.iconphoto(True, self.icono)
        except tk.TclError:
         pass

        
        
        # Variable de control para rastrear cambios en el campo de texto
        self.input_var = tk.StringVar()
        self.input_var.trace_add("write", self.calcular_en_tiempo_real)
        
        self.crear_interfaz()
        
    def crear_interfaz(self):
        """Construye y posiciona todos los elementos visuales (widgets)."""
        # Título principal
        lbl_titulo = tk.Label(
            self.root, 
            text="Estadísticas en Tiempo Real", 
            font=("Helvetica", 16, "bold"), 
            bg=self.bg_color, 
            fg=self.text_color
        )
        lbl_titulo.pack(pady=(20, 5))
        
        # Instrucciones
        lbl_instruccion = tk.Label(
            self.root, 
            text="Escribe números separados por comas o espacios:", 
            font=("Helvetica", 10), 
            bg=self.bg_color, 
            fg="#666666"
        )
        lbl_instruccion.pack(pady=(0, 10))
        
        # Campo de entrada (Entry)
        self.entry_numeros = tk.Entry(
            self.root, 
            textvariable=self.input_var, 
            font=("Helvetica", 12), 
            justify="center",
            bd=2,
            relief="groove"
        )
        self.entry_numeros.pack(padx=30, fill="x", ipady=6)
        self.entry_numeros.focus() # Pone el cursor listo para escribir
        
        # Contenedor tipo tarjeta para los resultados
        frame_resultados = tk.Frame(
            self.root, 
            bg=self.card_color, 
            bd=1, 
            relief="solid",
            highlightbackground="#e0e0e0",
            highlightthickness=1
        )
        frame_resultados.pack(padx=30, pady=25, fill="both", expand=True)
        
        # Etiquetas para mostrar los resultados
        self.lbl_media = self._crear_fila_resultado(frame_resultados, "Media:", 0)
        self.lbl_mediana = self._crear_fila_resultado(frame_resultados, "Mediana:", 1)
        self.lbl_moda = self._crear_fila_resultado(frame_resultados, "Moda:", 2)
        
        # Etiqueta inferior para mostrar estado o cantidad de datos
        self.lbl_estado = tk.Label(
            self.root, 
            text="Datos detectados: 0", 
            font=("Helvetica", 9), 
            bg=self.bg_color, 
            fg="#888888"
        )
        self.lbl_estado.pack(pady=(0, 15))

    def _crear_fila_resultado(self, parent, texto_etiqueta, fila):
        """Función auxiliar para crear filas estilizadas de resultados."""
        parent.grid_columnconfigure(0, weight=1)
        parent.grid_columnconfigure(1, weight=1)
        
        lbl_nombre = tk.Label(
            parent, 
            text=texto_etiqueta, 
            font=("Helvetica", 12, "bold"), 
            bg=self.card_color, 
            fg=self.text_color,
            anchor="w"
        )
        lbl_nombre.grid(row=fila, column=0, padx=20, pady=15, sticky="w")
        
        lbl_valor = tk.Label(
            parent, 
            text="-", 
            font=("Helvetica", 12), 
            bg=self.card_color, 
            fg=self.accent_color,
            anchor="e"
        )
        lbl_valor.grid(row=fila, column=1, padx=20, pady=15, sticky="e")
        
        return lbl_valor

    def calcular_en_tiempo_real(self, *args):
        """Se ejecuta automáticamente al modificar el texto. Extrae números y calcula."""
        texto = self.input_var.get()
        
        # Expresión regular que encuentra números enteros o decimales (positivos o negativos)
        tokens = re.findall(r'-?\d+(?:\.\d+)?', texto)
        
        # Si no hay números válidos, limpiamos los resultados
        if not tokens:
            self.lbl_media.config(text="-")
            self.lbl_mediana.config(text="-")
            self.lbl_moda.config(text="-")
            self.lbl_estado.config(text="Datos detectados: 0", fg="#888888")
            return
            
        try:
            # Convertir las cadenas encontradas a números flotantes
            numeros = [float(t) for t in tokens]
            self.lbl_estado.config(text=f"Datos detectados: {len(numeros)}", fg="#2e7d32")
            
            # 1. Cálculo de la Media (Promedio)
            media = statistics.mean(numeros)
            self.lbl_media.config(text=f"{media:.2f}")
            
            # 2. Cálculo de la Mediana
            mediana = statistics.median(numeros)
            self.lbl_mediana.config(text=f"{mediana:.2f}")
            
            # 3. Cálculo de la Moda (usando multimode para soportar múltiples modas)
            modas = statistics.multimode(numeros)
            if len(modas) == len(numeros) and len(numeros) > 1:
                # Si todos los números aparecen exactamente una vez
                self.lbl_moda.config(text="No hay moda")
            else:
                # Formatea los números para que no muestren '.0' si son enteros
                modas_formateadas = [f"{m:g}" for m in modas]
                self.lbl_moda.config(text=", ".join(modas_formateadas))
                
        except Exception as e:
            # Manejo seguro de errores inesperados
            self.lbl_estado.config(text="Error al procesar los datos", fg="#c62828")

if __name__ == "__main__":
    # Punto de entrada de la aplicación
    root = tk.Tk()
    app = EstadisticasApp(root)
    root.mainloop()