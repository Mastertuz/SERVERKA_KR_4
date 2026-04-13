import pytest
import pytest_asyncio
from faker import Faker
from httpx import ASGITransport, AsyncClient

from app.main import app
from app.storage import reset_users_store


@pytest.fixture(autouse=True)
def clear_store() -> None:
    reset_users_store()
    yield
    reset_users_store()


@pytest.fixture
def faker() -> Faker:
    return Faker("ru_RU")


@pytest_asyncio.fixture
async def async_client() -> AsyncClient:
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://testserver") as client:
        yield client
