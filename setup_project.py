#!/usr/bin/env python3
"""
Setup script for IRCTC Pub/Sub to BigQuery project
"""

from google.cloud import pubsub_v1
from google.cloud import bigquery
import os

# Configuration
PROJECT_ID = "gds-project-432013"
TOPIC_ID = "irctc-data"
DATASET_ID = "irctc_dwh"
TABLE_ID = "irctc_stream_tb"

def check_credentials():
    """Check if Google Cloud credentials are set up"""
    try:
        # Try to create a client to test credentials
        publisher = pubsub_v1.PublisherClient()
        print("✓ Google Cloud credentials are properly configured")
        return True
    except Exception as e:
        print(f"✗ Credentials error: {e}")
        print("\nTo fix this:")
        print("1. Install gcloud CLI: https://cloud.google.com/sdk/docs/install")
        print("2. Run: gcloud auth application-default login")
        print("3. Or set GOOGLE_APPLICATION_CREDENTIALS to your service account key file")
        return False

def create_pubsub_topic():
    """Create Pub/Sub topic if it doesn't exist"""
    try:
        publisher = pubsub_v1.PublisherClient()
        topic_path = publisher.topic_path(PROJECT_ID, TOPIC_ID)
        
        try:
            publisher.create_topic(request={"name": topic_path})
            print(f"✓ Created Pub/Sub topic: {TOPIC_ID}")
        except Exception as e:
            if "already exists" in str(e).lower():
                print(f"✓ Pub/Sub topic already exists: {TOPIC_ID}")
            else:
                raise e
        return True
    except Exception as e:
        print(f"✗ Failed to create Pub/Sub topic: {e}")
        return False

def create_bigquery_dataset_and_table():
    """Create BigQuery dataset and table if they don't exist"""
    try:
        client = bigquery.Client(project=PROJECT_ID)
        
        # Create dataset
        dataset_id = f"{PROJECT_ID}.{DATASET_ID}"
        try:
            dataset = bigquery.Dataset(dataset_id)
            dataset.location = "US"  # Change as needed
            client.create_dataset(dataset, timeout=30)
            print(f"✓ Created BigQuery dataset: {DATASET_ID}")
        except Exception as e:
            if "already exists" in str(e).lower():
                print(f"✓ BigQuery dataset already exists: {DATASET_ID}")
            else:
                raise e
        
        # Create table
        table_id = f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"
        
        schema = [
            bigquery.SchemaField("row_key", "STRING"),
            bigquery.SchemaField("name", "STRING"),
            bigquery.SchemaField("age", "INTEGER"),
            bigquery.SchemaField("email", "STRING"),
            bigquery.SchemaField("join_date", "DATE"),
            bigquery.SchemaField("last_login", "TIMESTAMP"),
            bigquery.SchemaField("loyalty_points", "INTEGER"),
            bigquery.SchemaField("account_balance", "FLOAT"),
            bigquery.SchemaField("is_active", "BOOLEAN"),
            bigquery.SchemaField("inserted_at", "TIMESTAMP"),
            bigquery.SchemaField("updated_at", "TIMESTAMP"),
            bigquery.SchemaField("loyalty_status", "STRING"),
            bigquery.SchemaField("account_age_days", "INTEGER"),
        ]
        
        try:
            table = bigquery.Table(table_id, schema=schema)
            client.create_table(table)
            print(f"✓ Created BigQuery table: {TABLE_ID}")
        except Exception as e:
            if "already exists" in str(e).lower():
                print(f"✓ BigQuery table already exists: {TABLE_ID}")
            else:
                raise e
        
        return True
    except Exception as e:
        print(f"✗ Failed to create BigQuery resources: {e}")
        return False

def main():
    print("Setting up IRCTC Pub/Sub to BigQuery project...")
    print(f"Project ID: {PROJECT_ID}")
    print("-" * 50)
    
    # Check credentials
    if not check_credentials():
        return False
    
    # Create Pub/Sub topic
    if not create_pubsub_topic():
        return False
    
    # Create BigQuery dataset and table
    if not create_bigquery_dataset_and_table():
        return False
    
    print("-" * 50)
    print("✓ Project setup completed successfully!")
    print("\nYou can now run:")
    print("  python irctc_mock_data_to_pubsub.py")
    return True

if __name__ == "__main__":
    main()