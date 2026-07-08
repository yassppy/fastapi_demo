import pytest

from dotenv import load_dotenv
from os import getenv

from sqlmodel import SQLModel, Session, create_engine
from fastapi.testclient import TestClient

from ...main import app
from ...db import get_session


# cargar variables de prueba
load_dotenv(".env.test")


TEST_DATABASE_URL = getenv("TEST_DATABASE_URL")


if not TEST_DATABASE_URL:
    raise ValueError(
        "TEST_DATABASE_URL no está configurado"
    )


# Engine exclusivo para pruebas
engine_test = create_engine(
    TEST_DATABASE_URL,
    echo=True,
    pool_pre_ping=True
)


@pytest.fixture
def session():

    # Crear tablas antes de la prueba
    SQLModel.metadata.create_all(engine_test)


    with Session(engine_test) as session:
        yield session


    # Limpiar después de la prueba
    SQLModel.metadata.drop_all(engine_test)



@pytest.fixture
def client(session):

    # reemplazar la sesión real
    def override_get_session():
        yield session


    app.dependency_overrides[get_session] = override_get_session


    with TestClient(app) as client:
        yield client


    # limpiar override
    app.dependency_overrides.clear()
