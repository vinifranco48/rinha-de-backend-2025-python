from pydantic import BaseModel
from uuid import UUID

class Payment(BaseModel):
    correlationId: UUID
    amount: float

class Summary(BaseModel):
    totalRequests: int
    totalAmount: float


class SummaryResponse(BaseModel):
    default: Summary
    fallback: Summary