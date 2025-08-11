from datetime import date
from typing import List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from ..soa_service import SoaService

# Create router
router = APIRouter(prefix="/api/soa", tags=["SOA Operations"])

# Initialize service
soa_service = SoaService()


class BeginningValuesRequest(BaseModel):
    """Simple request model"""
    account_numbers: List[str]
    quarter_start: date
    year_start: date


@router.post("/beginning-values")
async def get_beginning_values(request: BeginningValuesRequest):
    """Get beginning contract values for quarter and year start dates"""
    try:
        if not request.account_numbers:
            raise HTTPException(status_code=400, detail="Account numbers are required")
        
        # Get results as list of dictionaries
        result = soa_service.get_beginning_values(
            request.account_numbers, 
            request.quarter_start,
            request.year_start
        )
        
        # Return results directly
        if result:
            return {
                "success": True,
                "data": result,
                "count": len(result)
            }
        else:
            return {
                "success": False,
                "data": [],
                "count": 0
            }
            
    except Exception as e:
        print(f"Error in get_beginning_values: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "SOA Controller"} 