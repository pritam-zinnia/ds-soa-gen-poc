from fastapi import APIRouter, Query, HTTPException
from typing import Optional
from ..database import fetch_page, fetch_one

router = APIRouter(prefix="/soa", tags=["SOA Filter"])

@router.get("/filter")
async def filter_soa_data(
    limit: int = Query(default=50, ge=1, le=1000, description="Number of records to return"),
    offset: int = Query(default=0, ge=0, description="Number of records to skip"),
    agreement_id: Optional[str] = Query(default=None, description="Filter by Agreement ID"),
    account_num: Optional[str] = Query(default=None, description="Filter by Account Number"),
    agreement_type: Optional[str] = Query(default=None, description="Filter by Agreement Type Code")
):
    """
    Filter SOA data from COREQA database based on various criteria.
    
    This endpoint retrieves SOA data from the COREQA database with optional filtering
    and pagination support.
    """
    try:
        # Build the base SQL query
        base_sql = "SELECT AGRMNT_ID, ACCT_NUM, AGRMNT_TYPE_CODE, CNTRCT_ISSUE_DATE, CNTRCT_STAT_CODE, CNTRCT_TRMNTN_DATE, CO_CODE, INVSTMNT_TERM_CODE, INVSTMNT_TERM_DESC, INVSTR_NUM, LEGAL_PRDCT_NAME, MNTC_SYS_CODE, MKT_PRDCT_NAME, PLAN_ENTRY_DATE, PLAN_NUM FROM se2soaft.SOA_FLTR"
        
        # Build WHERE clause for filters
        where_conditions = []
        params = {}
        
        if agreement_id:
            where_conditions.append("AGRMNT_ID = :agreement_id")
            params["agreement_id"] = agreement_id
            
        if account_num:
            where_conditions.append("ACCT_NUM = :account_num")
            params["account_num"] = account_num
            
        if agreement_type:
            where_conditions.append("AGRMNT_TYPE_CODE = :agreement_type")
            params["agreement_type"] = agreement_type
        
        # Combine base SQL with WHERE clause
        if where_conditions:
            sql = f"{base_sql} WHERE {' AND '.join(where_conditions)}"
        else:
            sql = base_sql
        
        # Fetch paginated results from COREQA database
        results = fetch_page(sql, params, limit, offset, connection_type="primary")
        
        return {
            "success": True,
            "data": results,
            "pagination": {
                "limit": limit,
                "offset": offset,
                "count": len(results)
            },
            "database": "COREQA"
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"DB error: {str(e)}"
        )

@router.get("/filter/{agreement_id}")
async def get_soa_by_agreement_id(agreement_id: str):
    """
    Get SOA data for a specific agreement ID from COREQA database.
    """
    try:
        sql = "SELECT AGRMNT_ID, ACCT_NUM, AGRMNT_TYPE_CODE, CNTRCT_ISSUE_DATE, CNTRCT_STAT_CODE, CNTRCT_TRMNTN_DATE, CO_CODE, INVSTMNT_TERM_CODE, INVSTMNT_TERM_DESC, INVSTR_NUM, LEGAL_PRDCT_NAME, MNTC_SYS_CODE, MKT_PRDCT_NAME, PLAN_ENTRY_DATE, PLAN_NUM FROM se2soaft.SOA_FLTR WHERE AGRMNT_ID = :agreement_id"
        
        result = fetch_one(sql, {"agreement_id": agreement_id}, connection_type="primary")
        
        if not result:
            raise HTTPException(
                status_code=404,
                detail=f"Agreement ID {agreement_id} not found in COREQA database"
            )
        
        return {
            "success": True,
            "data": result,
            "database": "COREQA"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"DB error: {str(e)}"
        ) 