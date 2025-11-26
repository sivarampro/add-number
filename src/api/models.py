from pydantic import BaseModel, Field, validator
from typing import List, Union
from decimal import Decimal

class AdditionRequest(BaseModel):
    numbers: List[Union[int, float, str]] = Field(
        ..., 
        description="List of numbers to add. Supports integers, floats, and string representations for precision.",
        min_items=2,
        example=[1, 2.5, "3.14159"]
    )

    @validator('numbers')
    def validate_numbers(cls, v):
        for num in v:
            try:
                Decimal(str(num))
            except:
                raise ValueError(f"Invalid number format: {num}")
        return v

class AdditionResponse(BaseModel):
    result: str = Field(..., description="The precise sum of the numbers as a string.")
    count: int = Field(..., description="Number of elements added.")

class BatchAdditionRequest(BaseModel):
    batches: List[AdditionRequest] = Field(..., description="List of addition requests for batch processing.")

class BatchAdditionResponse(BaseModel):
    results: List[AdditionResponse] = Field(..., description="List of results corresponding to the batches.")

class HistoryItem(BaseModel):
    timestamp: str
    numbers: List[str]
    result: str

class HistoryResponse(BaseModel):
    history: List[HistoryItem]



