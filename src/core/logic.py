from decimal import Decimal, InvalidOperation
from typing import List, Union
from src.utils.logger import logger

def add_numbers(numbers: List[Union[int, float, str]]) -> Decimal:
    """
    Adds a list of numbers with high precision.
    
    Args:
        numbers: A list of numbers (int, float) or string representations of numbers.
        
    Returns:
        Decimal: The precise sum of the numbers.
        
    Raises:
        ValueError: If any input cannot be converted to a number.
    """
    log = logger.bind(operation="add_numbers", count=len(numbers))
    
    total = Decimal(0)
    
    for i, num in enumerate(numbers):
        try:
            # Convert to Decimal for precision
            val = Decimal(str(num))
            total += val
        except (InvalidOperation, ValueError) as e:
            log.error("invalid_input", index=i, value=num, error=str(e))
            raise ValueError(f"Invalid number at index {i}: {num}") from e
            
    log.info("success", total=str(total))
    return total
