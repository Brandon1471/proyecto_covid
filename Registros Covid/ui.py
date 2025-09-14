def pedir_datos_usuario():
    """
    Pide al usuario el límite de registros y el nombre del departamento.
    Retorna (limite, departamento).
    """
    try:
        limite = int(input("Ingrese número de registros a consultar (ej. 100): ").strip())
    except Exception:
        print("Entrada inválida. Usando 100 como límite.")
        limite = 100

    departamento = input("Ingrese nombre del departamento a consultar (ej. Antioquia): ").strip()
    return limite, departamento


def mostrar_resultados(df):
    """
    Muestra los resultados en formato tabulado.
    """
    if df.empty:
        print("No se encontraron registros para la consulta.")
        return

    for _, row in df.iterrows():
        print("Ciudad: {:20} | Departamento: {:15} | Edad: {:3} | Tipo: {:15} | Estado: {:10}".format(
            row.get("ciudad_municipio_nom", "N/A"),
            row.get("departamento_nom", "N/A"),
            row.get("edad", "N/A"),
            row.get("fuente_tipo_contagio", "N/A"),
            row.get("estado", "N/A")
        ))
