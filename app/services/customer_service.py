from typing import List, Optional
from uuid import UUID

from app.repositories.customer_repository import CustomerRepository
from app.schemas.customer import CustomerCreate, CustomerResponse, CustomerUpdate

class CustomerService:
    def __init__(self, repo: CustomerRepository):
        self.repo = repo

    async def create(self, payload: CustomerCreate) -> CustomerResponse:
        return await self.repo.create(payload)

    async def get_by_id(self, id: UUID) -> Optional[CustomerResponse]:
        return await self.repo.get_by_id(id)

    async def get_all(self, skip: int = 0, limit: int = 100) -> List[CustomerResponse]:
        return await self.repo.get_all(skip=skip, limit=limit)

    async def update(self, id: UUID, payload: CustomerUpdate) -> Optional[CustomerResponse]:
        return await self.repo.update(id, payload)

    async def delete(self, id: UUID) -> bool:
        return await self.repo.delete(id)
