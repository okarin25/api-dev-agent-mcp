from typing import List, Optional
from uuid import UUID
from pydantic import BaseModel, EmailStr, Field

class CustomerBase(BaseModel):
    name: str = Field(..., description="Customer full name")
    email: EmailStr = Field(..., description="Customer email address")
    points: int = Field(0, description="Customer loyalty points")

class CustomerCreate(CustomerBase):
    pass

class CustomerUpdate(BaseModel):
    name: Optional[str] = Field(None, description="Customer full name")
    email: Optional[EmailStr] = Field(None, description="Customer email address")
    points: Optional[int] = Field(None, description="Customer loyalty points")

class CustomerResponse(CustomerBase):
    id: UUID

    model_config = {
        "from_attributes": True,
    }
