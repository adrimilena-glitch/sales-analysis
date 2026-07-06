"""
main.py
Punto de entrada del programa.

Ejecutar con: python main.py
"""

from sales_analyzer import AdvancedSalesAnalyzer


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

    analyzer.generate_report()
    analyzer.save_outputs()


if __name__ == "__main__":
    main()
