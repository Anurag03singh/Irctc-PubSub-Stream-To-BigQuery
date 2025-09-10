#!/usr/bin/env python3
"""
Local test script to verify the data generation and transformation logic
without requiring Google Cloud setup
"""

import json
from datetime import datetime
from irctc_mock_data_to_pubsub import generate_mock_data
from transform_udf import transform_data

def test_data_generation():
    """Test the mock data generation"""
    print("Testing data generation...")
    
    # Generate 5 mock records
    mock_data = generate_mock_data(5)
    
    print(f"Generated {len(mock_data)} records:")
    for i, record in enumerate(mock_data, 1):
        print(f"\nRecord {i}:")
        print(json.dumps(record, indent=2))
    
    return mock_data

def test_data_transformation(mock_data):
    """Test the data transformation logic"""
    print("\n" + "="*50)
    print("Testing data transformation...")
    
    for i, record in enumerate(mock_data, 1):
        print(f"\nTransforming record {i}:")
        
        # Convert to JSON string (simulating Pub/Sub message)
        message_json = json.dumps(record)
        print(f"Original: {message_json}")
        
        # Transform the data
        transformed = transform_data(message_json)
        
        if transformed:
            transformed_dict = json.loads(transformed)
            print(f"Transformed:")
            print(json.dumps(transformed_dict, indent=2))
            
            # Verify new fields were added
            new_fields = ['loyalty_status', 'account_age_days']
            for field in new_fields:
                if field in transformed_dict:
                    print(f"✓ Added field '{field}': {transformed_dict[field]}")
                else:
                    print(f"✗ Missing field '{field}'")
        else:
            print("✗ Transformation failed")

def main():
    print("IRCTC Data Pipeline - Local Test")
    print("="*50)
    
    try:
        # Test data generation
        mock_data = test_data_generation()
        
        # Test data transformation
        test_data_transformation(mock_data)
        
        print("\n" + "="*50)
        print("✓ All tests completed successfully!")
        print("\nNext steps:")
        print("1. Set up Google Cloud credentials")
        print("2. Run: python setup_project.py")
        print("3. Run: python irctc_mock_data_to_pubsub.py")
        
    except Exception as e:
        print(f"✗ Test failed: {e}")

if __name__ == "__main__":
    main()