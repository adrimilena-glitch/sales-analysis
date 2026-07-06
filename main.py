"""
main.py
Punto de entrada del programa, con menu interactivo.

Ejecutar con: python main.py
"""

from sales_analyzer import AdvancedSalesAnalyzer


def mostrar_menu():
    print("\n=== Menu Principal ===")
    print("1. Ver reporte de ventas")
    print("2. Agregar una venta")
    print("3. Eliminar una venta")
    print("4. Guardar cambios en archivos de salida (JSON/CSV/Excel)")
    print("5. Salir")


def agregar_venta(analyzer):
    print("\n--- Agregar venta ---")
    date = input("Fecha (YYYY-MM-DD): ").strip()
    product = input("Producto: ").strip()

    try:
        quantity = int(input("Cantidad: ").strip())
        price = float(input("Precio: ").strip())
    except ValueError:
        print("Cantidad o precio invalido. No se agrego la venta.")
        return

    analyzer.add_record(date, product, quantity, price)
    print(f"Venta agregada: {product} x{quantity}")


def eliminar_venta(analyzer):
    print("\n--- Eliminar venta ---")
    records = analyzer.list_records()

    if not records:
        print("No hay ventas registradas.")
        return

    for i, record in enumerate(records, start=1):
        print(f"{i}. {record}")

    try:
        numero = int(input("Numero de la venta a eliminar: ").strip())
    except ValueError:
        print("Debes escribir un numero.")
        return

    try:
        eliminado = analyzer.delete_record(numero - 1)
        print(f"Venta eliminada: {eliminado}")
    except IndexError as error:
        print(f"Error: {error}")


def main():
    analyzer = AdvancedSalesAnalyzer(
        data_path="data/sales.csv",
        low_qty_threshold=2,
    )

    try:
        analyzer.load_data()
    except FileNotFoundError as error:
        print(f"Error: {error}")
        return

    while True:
        mostrar_menu()
        opcion = input("Elige una opcion: ").strip()

        if opcion == "1":
            analyzer.generate_report()
        elif opcion == "2":
            agregar_venta(analyzer)
        elif opcion == "3":
            eliminar_venta(analyzer)
        elif opcion == "4":
            analyzer.save_outputs()
        elif opcion == "5":
            print("Hasta luego.")
            break
        else:
            print("Opcion invalida, intenta de nuevo.")


if __name__ == "__main__":
    main()
