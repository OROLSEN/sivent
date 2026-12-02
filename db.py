import os
from dotenv import load_dotenv
import oracledb

load_dotenv()


def obtener_conexion():
    user = os.getenv("ORACLE_USER")
    password = os.getenv("ORACLE_PASSWORD")
    dsn = os.getenv("ORACLE_DSN")
    wallet_dir = os.getenv("ORACLE_WALLET_DIR")

    return oracledb.connect(
        user=user,
        password=password,
        dsn=dsn,
        config_dir=wallet_dir,
        wallet_location=wallet_dir,
        wallet_password=password,
    )