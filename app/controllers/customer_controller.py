from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from uuid import UUID

from app.schemas.customer import (
    CustomerCreate,
    CustomerResponse,
    CustomerUpdate,
)
from app.services.customer_service import CustomerService
from app.repositories.customer_repository import CustomerRepository

router = APIRouter(prefix="/customers", tags=["Customers"])

async def get_customer_service() -> CustomerService:
    repo = CustomerRepository()
    return CustomerService(repo=repo)

@router.post("", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED)
async def create_customer(
    payload: CustomerCreate,
    service: CustomerService = Depends(get_customer_service),
):
    return await service.create(payload)

@router.get("", response_model=List[CustomerResponse])
async def list_customers(
    skip: int = 0,
    limit: int = 100,
    service: CustomerService = Depends(get_customer_service),
):
    return await service.get_all(skip=skip, limit=limit)

@router.get("/{id}", response_model=CustomerResponse)
async def get_customer_by_id(
    id: UUID,
    service: CustomerService = Depends(get_customer_service),
):
    entity = await service.get_by_id(id)
    if not entity:
        raise HTTPException(status_code=404, detail="Customer not found")
    return entity

@router.put("/{id}", response_model=CustomerResponse)
async def update_customer(
    id: UUID,
    payload: CustomerUpdate,
    service: CustomerService = Depends(get_customer_service),
):
    updated = await service.update(id, payload)
    if not updated:
        raise HTTPException(status_code=404, detail="Customer not found")
    return updated

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_customer(
    id: UUID,
    service: CustomerService = Depends(get_customer_service),
):
    deleted = await service.delete(id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Customer not found")
