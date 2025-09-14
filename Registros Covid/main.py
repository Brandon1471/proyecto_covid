from api import fetch_casos
from ui import pedir_datos_usuario, mostrar_resultados

def main():
    limite, departamento = pedir_datos_usuario()
    df = fetch_casos(limite, departamento)
    mostrar_resultados(df)

if __name__ == "__main__":
    main()
