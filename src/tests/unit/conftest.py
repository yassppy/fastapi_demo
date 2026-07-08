import pytest

from sqlmodel import SQLModel, Session, create_engine
from sqlalchemy.pool import StaticPool

from fastapi.testclient import TestClient

from ...main import app
from ...db import get_session


engine_test = create_engine(
    "sqlite://",
    connect_args={
        "check_same_thread": False
    },
    poolclass=StaticPool
)


@pytest.fixture
def session():

    SQLModel.metadata.create_all(engine_test)

    with Session(engine_test) as session:
        yield session

    SQLModel.metadata.drop_all(engine_test)


@pytest.fixture
def client(session):

    def override_get_session():
        yield session

    app.dependency_overrides[get_session] = override_get_session

    return TestClient(app)
