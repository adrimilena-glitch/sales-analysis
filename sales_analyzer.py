"""
sales_analyzer.py

Version orientada a objetos del proyecto "Sales Analysis" del curso
"Python for AI" (Datalumina / Dave Ebbelaar). Junta todo lo visto en
el curso: manejo de archivos (pandas), organizacion en funciones ->
ahora en clases, manejo de errores (try/except) y herencia.
"""

import os
import pandas as pd


class SalesRecord:
    """Representa una sola linea de venta (un producto vendido en una fecha)."""

    def __init__(self, date, product, quantity, price):
        self.date = date
        self.product = product
        self.quantity = int(quantity)   # puede lanzar ValueError si no es un numero
        self.price = float(price)

    def get_total(self):
        """Calcula el total de esta linea (cantidad x precio)."""
        return self.quantity * self.price

    def __repr__(self):
        return f"SalesRecord({self.date}, {self.product}, qty={self.quantity})"


class SalesAnalyzer:
    """
    Clase base: carga datos de ventas desde un CSV, los valida y
    genera reportes y archivos de salida (JSON, CSV, Excel).
    """

    # Atributo de clase: compartido por todas las instancias
    supported_formats = ["json", "csv", "excel"]

    def __init__(self, data_path, output_dir="output"):
        self.data_path = data_path      # atributo de instancia
        self.output_dir = output_dir    # atributo de instancia
        self.records = []                # lista de SalesRecord cargados
        self.errors = []                 # filas que no se pudieron procesar

    def load_data(self):
        """Lee el CSV con pandas y crea un SalesRecord por cada fila valida."""
        if not os.path.exists(self.data_path):
            raise FileNotFoundError(f"No se encontro el archivo: {self.data_path}")

        df = pd.read_csv(self.data_path)

        for i, row in df.iterrows():
            try:
                record = SalesRecord(
                    date=row["date"],
                    product=row["product"],
                    quantity=row["quantity"],
                    price=row["price"],
                )
                self.records.append(record)
            except (ValueError, KeyError) as error:
                self.errors.append(f"Fila {i + 2} del CSV: {error}")

        return self  # permite encadenar: SalesAnalyzer(...).load_data().generate_report()

    def format_currency(self, amount):
        """Formatea un numero como moneda."""
        return f"${amount:,.2f}"

    def total_sales(self):
        """Suma el total de todas las ventas cargadas."""
        return sum(record.get_total() for record in self.records)

    def sales_by_product(self):
        """Devuelve un diccionario {producto: total_vendido}."""
        summary = {}
        for record in self.records:
            summary[record.product] = summary.get(record.product, 0) + record.get_total()
        return summary

    def best_selling_product(self):
        """Devuelve el producto con mayor total vendido, o None si no hay datos."""
        summary = self.sales_by_product()
        if not summary:
            return None
        return max(summary, key=summary.get)

    def get_errors(self):
        return self.errors

    def add_record(self, date, product, quantity, price):
        """Crea un SalesRecord nuevo y lo agrega a la lista."""
        record = SalesRecord(date, product, quantity, price)
        self.records.append(record)
        return record

    def delete_record(self, index):
        """Elimina un record por su posicion (0 = primero). Lanza IndexError si no existe."""
        if 0 <= index < len(self.records):
            return self.records.pop(index)
        raise IndexError(f"No existe una venta con el numero {index + 1}")

    def list_records(self):
        """Devuelve la lista actual de records (para mostrarlos numerados en el menu)."""
        return self.records

    def generate_report(self):
        """Imprime en consola un reporte legible de las ventas."""
        print("=== Reporte de Ventas ===")
        for record in self.records:
            total = self.format_currency(record.get_total())
            print(f"{record.date} | {record.product:<10} | cantidad={record.quantity:<3} | {total}")

        print("\n--- Totales por producto ---")
        for product, total in self.sales_by_product().items():
            print(f"{product:<10}: {self.format_currency(total)}")

        print(f"\nTotal general: {self.format_currency(self.total_sales())}")

        if self.records:
            print(f"Producto mas vendido: {self.best_selling_product()}")

        if self.errors:
            print("\n--- Filas con errores (omitidas) ---")
            for error in self.errors:
                print(f"  * {error}")

    def save_outputs(self):
        """Guarda los resultados en JSON, CSV y Excel dentro de output_dir."""
        os.makedirs(self.output_dir, exist_ok=True)

        data = [
            {
                "date": r.date,
                "product": r.product,
                "quantity": r.quantity,
                "price": r.price,
                "total": r.get_total(),
            }
            for r in self.records
        ]
        df = pd.DataFrame(data)

        df.to_json(os.path.join(self.output_dir, "sales_report.json"), orient="records", indent=2)
        df.to_csv(os.path.join(self.output_dir, "sales_report.csv"), index=False)
        df.to_excel(os.path.join(self.output_dir, "sales_report.xlsx"), index=False)

        print(f"\nReportes guardados en '{self.output_dir}/' (JSON, CSV, Excel)")


class AdvancedSalesAnalyzer(SalesAnalyzer):
    """
    Ejemplo de herencia: extiende SalesAnalyzer para agregar filtros
    por producto y deteccion de ventas de bajo volumen.
    """

    def __init__(self, data_path, output_dir="output", low_qty_threshold=2):
        super().__init__(data_path, output_dir)  # inicializa la clase padre
        self.low_qty_threshold = low_qty_threshold

    def filter_by_product(self, product_name):
        """Devuelve solo las ventas de un producto especifico."""
        return [r for r in self.records if r.product.lower() == product_name.lower()]

    def low_quantity_sales(self):
        """Ventas con cantidad igual o menor al umbral configurado."""
        return [r for r in self.records if r.quantity <= self.low_qty_threshold]

    def generate_report(self):
        """Sobrescribe (override) el metodo del padre y le agrega una seccion extra."""
        super().generate_report()  # reutiliza el reporte de SalesAnalyzer
        print(f"\n--- Ventas con cantidad <= {self.low_qty_threshold} ---")
        for record in self.low_quantity_sales():
            print(f"  {record}")
