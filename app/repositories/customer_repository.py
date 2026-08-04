from typing import Dict, List, Optional
from uuid import UUID, uuid4

from app.schemas.customer import CustomerCreate, CustomerResponse, CustomerUpdate

class CustomerRepository:
    def __init__(self):
        self._store: Dict[UUID, Dict] = {}

    async def create(self, payload: CustomerCreate) -> CustomerResponse:
        customer_id = uuid4()
        customer_data = {"id": customer_id, **payload.model_dump()}
        self._store[customer_id] = customer_data
        return CustomerResponse(**customer_data)

    async def get_by_id(self, id: UUID) -> Optional[CustomerResponse]:
        customer_data = self._store.get(id)
        if not customer_data:
            return None
        return CustomerResponse(**customer_data)

    async def get_all(self, skip: int = 0, limit: int = 100) -> List[CustomerResponse]:
        results = list(self._store.values())[skip : skip + limit]
        return [CustomerResponse(**item) for item in results]

    async def update(self, id: UUID, payload: CustomerUpdate) -> Optional[CustomerResponse]:
        customer_data = self._store.get(id)
        if not customer_data:
            return None

        update_data = payload.model_dump(exclude_unset=True)
        customer_data.update(update_data)
        self._store[id] = customer_data
        return CustomerResponse(**customer_data)

    async def delete(self, id: UUID) -> bool:
        return self._store.pop(id, None) is not None
