# Sales Analysis (version con clases)

Proyecto basado en la seccion de Clases (OOP) del curso "Python for AI"
de Datalumina. Toma el proyecto de analisis de ventas del curso (hecho
con funciones) y lo reescribe usando clases, herencia y manejo de errores.

## Estructura

```
sales-analysis/
├── data/
│   └── sales.csv          # datos de entrada (una fila tiene un error a proposito)
├── sales_analyzer.py       # clases: SalesRecord, SalesAnalyzer, AdvancedSalesAnalyzer
├── main.py                 # punto de entrada
├── requirements.txt
└── output/                 # se crea sola al ejecutar (JSON, CSV, Excel)
```

## Como ejecutarlo en VS Code

1. Abre esta carpeta en VS Code: `File > Open Folder`
2. Abre una terminal (`` Ctrl+` ``) y crea un entorno virtual:
   - Windows: `python -m venv .venv` luego `.venv\Scripts\activate`
   - Mac/Linux: `python3 -m venv .venv` luego `source .venv/bin/activate`
3. Instala las dependencias:
   ```
   pip install -r requirements.txt
   ```
4. Ejecuta el programa:
   ```
   python main.py
   ```

## Que hace

- Lee `data/sales.csv` con pandas y crea un objeto `SalesRecord` por fila.
- La fila con `quantity=abc` falla a proposito y queda registrada en
  `errors` (asi se ve el `try/except` funcionando en vez de que el programa truene).
- `SalesAnalyzer` calcula totales, ventas por producto y el producto mas vendido.
- `AdvancedSalesAnalyzer` hereda de `SalesAnalyzer` (con `super()`) y agrega
  el filtro de ventas con poca cantidad, ademas de sobrescribir `generate_report`.
- Al final guarda los resultados en `output/sales_report.json`, `.csv` y `.xlsx`.

## Conceptos de clases que cubre

`__init__` y `self` · atributos de instancia vs atributos de clase ·
metodos · herencia (`super()`) · sobrescritura de metodos (`override`)
