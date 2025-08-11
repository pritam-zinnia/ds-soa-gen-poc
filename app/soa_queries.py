from datetime import date
from typing import List, Dict, Any
from app.database import get_connection


def find_beginning_values(account_numbers: List[str], quarter_start: date, year_start: date) -> List[Dict[str, Any]]:
    """
    Find beginning contract values for quarters and years.
    
    This is the Python equivalent of the Spring Boot JPA query:
    - Uses CTE (Common Table Expression) for aggregation
    - Finds quarter and year beginning values
    - Joins with policy table for plan codes
    
    Args:
        account_numbers: List of contract numbers to query
        quarter_start: Quarter start date
        year_start: Year start date
    
    Returns:
        List of dictionaries containing contract value projections
    """
    
    # Convert list to comma-separated string for SQL IN clause
    account_numbers_str = "','".join(account_numbers)
    
    sql = f"""
    /* Aggregate first → one row per policy, keeps join & group light */
    WITH cv_agg AS (
        SELECT CV_CONT,
               CV_POL_NUM,
               MAX(CASE WHEN CV_VALDATE = ?
                        THEN CV_ACCOUNTVAL END) AS q_val,
               MAX(CASE WHEN CV_VALDATE = ?
                        THEN CV_ACCOUNTVAL END) AS y_val
        FROM   T_LICV_CASH_VALUE_QUOTE
        WHERE  CV_CONT IN ('{account_numbers_str}')
        GROUP BY CV_CONT, CV_POL_NUM
    )
    SELECT
        cv.CV_CONT                 AS contractNum,
        po.PO_PLN_CODE             AS planCode,
        cv.CV_POL_NUM              AS polNum,
        COALESCE(cv.q_val, 0)      AS QuarterBeginningValue,
        COALESCE(cv.y_val, 0)      AS YearBeginningValue
    FROM       cv_agg       cv
    JOIN       T_LIPO_POLICY po  ON po.PO_POL_NUM = cv.CV_POL_NUM
    """
    
    try:
        # Get connection directly
        conn = get_connection("lcqual")
        cursor = conn.cursor()
        
        # Execute query with parameters
        cursor.execute(sql, [quarter_start, year_start])
        
        # Get column names
        columns = [desc[0] for desc in cursor.description]
        print(f"🔍 Columns: {columns}")
        
        # Fetch all rows
        rows = cursor.fetchall()
        print(f"🔍 Found {len(rows)} rows")
        print(f"🔍 First row: {rows[0] if rows else 'No rows'}")
        print(f"🔍 First row type: {type(rows[0]) if rows else 'No rows'}")
        
        # Convert to list of dictionaries
        result = []
        for i, row in enumerate(rows):
            print(f"🔍 Processing row {i}: {row}")
            
            # Handle the actual row structure
            if isinstance(row, tuple) and len(row) == 1:
                # Row is a single tuple, extract the actual values
                actual_row = row[0]
                print(f"🔍 Extracted actual row: {actual_row}")
                
                if isinstance(actual_row, tuple) and len(actual_row) == 5:
                    # Now we have the actual column values
                    row_dict = {
                        'contractNum': str(actual_row[0]) if actual_row[0] is not None else '',
                        'planCode': str(actual_row[1]) if actual_row[1] is not None else '',
                        'polNum': str(actual_row[2]) if actual_row[2] is not None else '',
                        'QuarterBeginningValue': float(actual_row[3]) if actual_row[3] is not None else 0.0,
                        'YearBeginningValue': float(actual_row[4]) if actual_row[4] is not None else 0.0
                    }
                else:
                    print(f"❌ Unexpected actual row structure: {actual_row}")
                    continue
            else:
                # Normal row structure
                row_dict = dict(zip(columns, row))
            
            result.append(row_dict)
            print(f"🔍 Final row dict: {row_dict}")
        
        # Close cursor
        cursor.close()
        
        return result
        
    except Exception as e:
        print(f"❌ Error in find_beginning_values: {e}")
        import traceback
        traceback.print_exc()
        return [] 