# Calculadora Estadística en Tiempo Real (Python + Tkinter)

Aplicación de escritorio en Python con `tkinter` para calcular **media, mediana y moda** de forma automática mientras escribes, lista para empaquetarse como `.exe` en Windows con PyInstaller.

## Características
- **Cálculo en vivo:** actualiza los resultados al escribir o borrar sin pulsar un botón.
- **Entrada flexible:** admite números separados por comas o espacios, decimales y negativos.
- **Moda completa:** detecta empates (bimodal/multimodal) o indica si no hay moda.
- **Empaquetado Windows:** soporta recursos gráficos internos (`_MEIPASS` + `--add-data`).

## Estructura del proyecto
```text
.
├── estadistica.py          # Interfaz gráfica en Tkinter
├── images/
│   └── Estadistca.png      # Imagen / recurso visual de la app
└── README.md
