import psycopg
import pandas as pd
from getpass import getpass
from pathlib import Path

# 1. Credenciales de DigitalOcean
HOST = "postgres-practica-do-user-45054670-0.h.db.ondigitalocean.com"
PORT = 25060
DATABASE = "smoothies_store_db"
USER = "doadmin"
PASSWORD = getpass("Contraseña PostgreSQL: ")

# 2. Carpeta de salida dentro del proyecto
PROYECTO = Path(__file__).resolve().parent.parent
CARPETA = PROYECTO / "data" / "landing"

OUTPUT = CARPETA / "customer.csv"
OUTPUT2 = CARPETA / "sales_order.csv"
OUTPUT3 = CARPETA / "order_item.csv"
OUTPUT4 = CARPETA / "product.csv"

try:
    # Crear la carpeta si no existe
    CARPETA.mkdir(parents=True, exist_ok=True)

    # 3. Conectar a PostgreSQL
    with psycopg.connect(
            host=HOST,
            port=PORT,
            dbname=DATABASE,
            user=USER,
            password=PASSWORD,
            sslmode="require",
            connect_timeout=10
    ) as conn:

        print("¡Conexión exitosa!")

        # 4. Extraer los registros
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM public.customer;")
            columnas = [col.name for col in cursor.description]
            registros = cursor.fetchall()

            cursor.execute("SELECT * FROM public.sales_order;")
            columnas2 = [col.name for col in cursor.description]
            registros2 = cursor.fetchall()

            cursor.execute("SELECT * FROM public.order_item;")
            columnas3 = [col.name for col in cursor.description]
            registros3 = cursor.fetchall()

            cursor.execute("SELECT * FROM public.product;")
            columnas4 = [col.name for col in cursor.description]
            registros4 = cursor.fetchall()

    # 5. Convertir a DataFrame
    df = pd.DataFrame(registros, columns=columnas)
    df2 = pd.DataFrame(registros2, columns=columnas2)
    df3 = pd.DataFrame(registros3, columns=columnas3)
    df4 = pd.DataFrame(registros4, columns=columnas4)

    print("Registros extraídos:", len(df))
    print("Columnas:", list(df.columns))

    print("Registros extraidos:", len(df2))
    print("Columnas:", list(df2.columns))

    print("Registros extraidos:", len(df3))
    print("Columnas:", list(df3.columns))

    print("Registros extraidos:", len(df4))
    print("Columnas:", list(df4.columns))

    # 6. Guardar como CSV
    df.to_csv(OUTPUT, index=False, encoding="utf-8-sig")
    df2.to_csv(OUTPUT2, index=False, encoding="utf-8-sig")
    df3.to_csv(OUTPUT3, index=False, encoding="utf-8-sig")
    df4.to_csv(OUTPUT4, index=False, encoding="utf-8-sig")

    print("Archivo CSV generado correctamente.")

    print("Ubicación:", OUTPUT.resolve())
    print("Ubicación:", OUTPUT2.resolve())
    print("Ubicación:", OUTPUT3.resolve())
    print("Ubicacion:", OUTPUT4.resolve())


except (psycopg.Error, OSError, ValueError) as error:
    print("Error:", error)
