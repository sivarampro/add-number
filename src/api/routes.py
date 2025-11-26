from fastapi import APIRouter, HTTPException, BackgroundTasks
from src.api.models import AdditionRequest, AdditionResponse, BatchAdditionRequest, BatchAdditionResponse, HistoryResponse
from src.core.logic import add_numbers
from src.core.history import history_repo
from src.utils.logger import logger
import asyncio
from decimal import Decimal

router = APIRouter()

@router.post("/add", response_model=AdditionResponse)
async def add(request: AdditionRequest):
    """
    Adds a list of numbers with high precision.
    """
    log = logger.bind(endpoint="/add")
    try:
        result = add_numbers(request.numbers)
        result_str = str(result)
        
        # Save to history
        history_repo.add(request.numbers, result_str)
        
        log.info("request_processed", count=len(request.numbers))
        return AdditionResponse(result=result_str, count=len(request.numbers))
    except ValueError as e:
        log.error("validation_error", error=str(e))
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        log.exception("unexpected_error")
        raise HTTPException(status_code=500, detail="Internal Server Error")

@router.post("/add/batch", response_model=BatchAdditionResponse)
async def add_batch(request: BatchAdditionRequest):
    """
    Process multiple addition requests in parallel (simulated).
    """
    log = logger.bind(endpoint="/add/batch", batch_size=len(request.batches))
    
    results = []
    for batch in request.batches:
        try:
            res = add_numbers(batch.numbers)
            res_str = str(res)
            # Optionally save batch items to history? 
            # For now, let's skip batch history to keep it simple or add them individually.
            # Let's add them individually for completeness.
            history_repo.add(batch.numbers, res_str)
            
            results.append(AdditionResponse(result=res_str, count=len(batch.numbers)))
        except ValueError as e:
            log.error("batch_item_error", error=str(e))
            raise HTTPException(status_code=400, detail=f"Error in batch: {str(e)}")
            
    log.info("batch_processed")
    return BatchAdditionResponse(results=results)

@router.get("/history", response_model=HistoryResponse)
async def get_history():
    """
    Retrieve the recent calculation history.
    """
    items = history_repo.get_recent(limit=20)
    return HistoryResponse(history=items)


