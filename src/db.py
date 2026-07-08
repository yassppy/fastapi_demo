from os import getenv
from dotenv import load_dotenv
from fastapi import Depends, FastAPI
from sqlmodel import Session, create_engine, SQLModel
from typing import Annotated
from contextlib import asynccontextmanager

# Cargar las variables de entorno desde un archivo .env
load_dotenv()

# Obtener la URL de la base de datos desde las variables de entorno
DATABASE_URL = str(getenv("DATABASE_URL"))

if not DATABASE_URL:
    raise ValueError("DATABASE_URL no está definido en el archivo .env")

# Crear el motor de la base de datos
engine = create_engine(
    DATABASE_URL,
    echo=True,  # Muestra las queries SQL (opcional, quita en producción)
    pool_pre_ping=True,  # Verifica la conexión antes de usarla
)

def get_session():
    """Cada usuario va a tener una sesión al hacer request que se cierra automáticamente al terminar"""
    with Session(engine) as session:
        yield session

# Alias para la dependencia de la sesión
SessionDep = Annotated[Session, Depends(get_session)]

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager para FastAPI
    Se ejecuta al iniciar y apagar la aplicación
    """
    # ============ STARTUP ============
    print("🚀 Iniciando aplicación...")
    print(f"📊 Conectando a: {DATABASE_URL}")

    # Crear todas las tablas
    SQLModel.metadata.create_all(engine)
    print("✅ Tablas creadas/verificadas")

    yield  # La aplicación corre aquí

    # ============ SHUTDOWN ============
    print("🛑 Cerrando aplicación...")
    engine.dispose()
    print("❌ Conexión cerrada")
