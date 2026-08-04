import pytest
from unittest.mock import AsyncMock
from uuid import uuid4

from app.services.customer_service import CustomerService
from app.schemas.customer import CustomerCreate, CustomerUpdate

@pytest.fixture
def mock_repo():
    return AsyncMock()

@pytest.fixture
def service(mock_repo):
    return CustomerService(repo=mock_repo)

@pytest.mark.asyncio
async def test_create_customer_success(service, mock_repo):
    payload = CustomerCreate(name="Jane Doe", email="jane.doe@example.com", points=10)
    mock_repo.create.return_value = {"id": uuid4(), **payload.model_dump()}

    result = await service.create(payload)

    assert result is not None
    mock_repo.create.assert_called_once_with(payload)

@pytest.mark.asyncio
async def test_get_customer_by_id(service, mock_repo):
    test_id = uuid4()
    mock_repo.get_by_id.return_value = {"id": test_id, "name": "Jane Doe", "email": "jane.doe@example.com", "points": 10}

    result = await service.get_by_id(test_id)

    assert result is not None
    mock_repo.get_by_id.assert_called_once_with(test_id)

@pytest.mark.asyncio
async def test_get_all_customers(service, mock_repo):
    mock_repo.get_all.return_value = [
        {"id": uuid4(), "name": "Jane Doe", "email": "jane.doe@example.com", "points": 10}
    ]

    result = await service.get_all(skip=0, limit=10)

    assert isinstance(result, list)
    mock_repo.get_all.assert_called_once_with(skip=0, limit=10)

@pytest.mark.asyncio
async def test_update_customer(service, mock_repo):
    test_id = uuid4()
    payload = CustomerUpdate(points=20)
    mock_repo.update.return_value = {"id": test_id, "name": "Jane Doe", "email": "jane.doe@example.com", "points": 20}

    result = await service.update(test_id, payload)

    assert result is not None
    mock_repo.update.assert_called_once_with(test_id, payload)

@pytest.mark.asyncio
async def test_delete_customer(service, mock_repo):
    test_id = uuid4()
    mock_repo.delete.return_value = True

    result = await service.delete(test_id)

    assert result is True
    mock_repo.delete.assert_called_once_with(test_id)
