from datetime import date
from typing import List, Dict, Any
from .soa_queries import find_beginning_values


class SoaService:
    """Simple service layer for SOA operations"""
    
    def get_beginning_values(self, account_numbers: List[str], quarter_start: date, year_start: date) -> List[Dict[str, Any]]:
        """Get beginning values for specific quarter and year dates"""
        return find_beginning_values(account_numbers, quarter_start, year_start) 