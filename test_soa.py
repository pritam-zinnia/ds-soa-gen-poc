#!/usr/bin/env python3
"""
Simple test script for SOA queries
"""

import sys
from pathlib import Path

# Add app directory to path
sys.path.insert(0, str(Path(__file__).parent / "app"))

from datetime import date
from soa_queries import find_beginning_values
from soa_service import SoaService


def test_soa_queries():
    """Test the SOA query functions"""
    print("🧪 Testing SOA Queries...")
    
    # Test data
    account_numbers = ["BET5530113", "TEST123"]
    quarter_start = date(2024, 1, 1)  # Q1 2024
    year_start = date(2024, 1, 1)     # 2024
    
    try:
        # Test direct query function
        print(f"📊 Testing find_beginning_values...")
        result = find_beginning_values(account_numbers, quarter_start, year_start)
        print(f"✅ Query executed successfully")
        print(f"   Result type: {type(result)}")
        print(f"   Result count: {len(result)}")
        
        if result:
            print(f"   First row: {result[0]}")
            print(f"   Columns: {list(result[0].keys()) if result else []}")
        
        # Test service layer
        print(f"\n🔧 Testing service layer...")
        service = SoaService()
        result = service.get_beginning_values(account_numbers, quarter_start, year_start)
        print(f"✅ Service executed successfully")
        print(f"   Result count: {len(result)}")
        
        # Test data operations
        print(f"\n📈 Testing data operations...")
        if result:
            # Show summary statistics
            print(f"   Total contracts: {len(result)}")
            
            # Check if QuarterBeginningValue column exists and show stats
            if 'QuarterBeginningValue' in result[0]:
                quarter_values = [item.get('QuarterBeginningValue', 0) for item in result]
                print(f"   Quarter value stats: min={min(quarter_values)}, max={max(quarter_values)}")
            
            # Check if YearBeginningValue column exists and show stats
            if 'YearBeginningValue' in result[0]:
                year_values = [item.get('YearBeginningValue', 0) for item in result]
                print(f"   Year value stats: min={min(year_values)}, max={max(year_values)}")
        
        print(f"\n🎉 All tests completed successfully!")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    test_soa_queries() 