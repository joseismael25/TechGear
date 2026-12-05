"""Conexión asíncrona centralizada con MongoDB Atlas usando PyMongo."""
import os
from pathlib import Path

from dotenv import load_dotenv
from pymongo import AsyncMongoClient

# Render Secret File y archivo .env local.
load_dotenv("/etc/secrets/.env")
load_dotenv(Path(__file__).resolve().parents[1] / ".env")

MONGO_URI = os.getenv("MONGO_URI", "").strip()

client = (
    AsyncMongoClient(
        MONGO_URI,
        serverSelectionTimeoutMS=15000,
        connectTimeoutMS=15000,
        tls=True,
    )
    if MONGO_URI
    else None
)

database = client["techgear_db"] if client is not None else None


def get_database():
    """Devuelve la base de datos o informa de una configuración ausente."""
    if database is None:
        raise RuntimeError("Falta configurar MONGO_URI en las variables de entorno de Render.")
    return database


async def close_database_connection():
    """Cierra el cliente asíncrono al apagar la API."""
    if client is not None:
        await client.close()
