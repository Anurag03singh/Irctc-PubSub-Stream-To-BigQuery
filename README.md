# IRCTC Pub/Sub Stream to BigQuery Project

A Google Cloud data pipeline that generates mock IRCTC (Indian Railway) user data, publishes it to Pub/Sub, transforms it, and stores it in BigQuery.

## Architecture

```
Mock Data Generator → Pub/Sub Topic → Data Transformation → BigQuery Table
```

## Features

- **Mock Data Generation**: Creates realistic IRCTC user data with random values
- **Pub/Sub Integration**: Publishes data to Google Cloud Pub/Sub topic
- **Data Transformation**: Cleans, validates, and enriches data
- **BigQuery Storage**: Stores processed data in a structured table
- **Local Testing**: Test data generation and transformation without GCP setup

## Project Structure

```
├── irctc_mock_data_to_pubsub.py    # Main data publisher script
├── transform_udf.py                # Data transformation functions
├── bigquery_create_table.sql       # BigQuery table schema
├── setup_project.py                # GCP resources setup script
├── test_local.py                   # Local testing script
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

## Prerequisites

- Python 3.7+
- Google Cloud Project with billing enabled
- Google Cloud SDK (gcloud CLI) or Service Account key
- Required APIs enabled:
  - Pub/Sub API
  - BigQuery API

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd irctc-pubsub-bigquery
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up Google Cloud authentication (choose one):

**Option A: Using gcloud CLI**
```bash
gcloud auth application-default login
```

**Option B: Using Service Account**
```bash
export GOOGLE_APPLICATION_CREDENTIALS="path/to/your/service-account-key.json"
```

## Usage

### 1. Test Locally (No GCP Required)
```bash
python test_local.py
```

### 2. Setup GCP Resources
```bash
python setup_project.py
```

### 3. Run the Data Pipeline
```bash
python irctc_mock_data_to_pubsub.py
```

### 4. Create BigQuery Table
Execute the SQL in `bigquery_create_table.sql` in the BigQuery console or use:
```bash
bq query --use_legacy_sql=false < bigquery_create_table.sql
```

## Configuration

Update the following variables in the scripts as needed:

- `project_id`: Your Google Cloud Project ID
- `topic_id`: Pub/Sub topic name
- `dataset_id`: BigQuery dataset name
- `table_id`: BigQuery table name

## Data Schema

The pipeline generates and processes the following fields:

| Field | Type | Description |
|-------|------|-------------|
| row_key | STRING | Unique identifier (UUID) |
| name | STRING | User name (capitalized) |
| age | INTEGER | User age (18-90) |
| email | STRING | User email (lowercase) |
| join_date | DATE | Account creation date |
| last_login | TIMESTAMP | Last login timestamp |
| loyalty_points | INTEGER | Loyalty program points |
| account_balance | FLOAT | Account balance |
| is_active | BOOLEAN | Account status |
| inserted_at | TIMESTAMP | Record insertion time |
| updated_at | TIMESTAMP | Last update time |
| loyalty_status | STRING | Platinum/Standard (enriched field) |
| account_age_days | INTEGER | Days since account creation (calculated field) |

## Data Transformations

The `transform_udf.py` script performs:

- **Data Cleaning**: Capitalizes names, converts emails to lowercase
- **Data Validation**: Ensures proper data types and handles missing values
- **Data Enrichment**: Adds loyalty status based on points threshold
- **Timestamp Conversion**: Converts to ISO format for BigQuery compatibility
- **Calculated Fields**: Adds account age in days

## Monitoring

- Check Pub/Sub topic metrics in Google Cloud Console
- Monitor BigQuery job history for data ingestion
- Use Cloud Logging for error tracking

## Troubleshooting

### Authentication Issues
```
Error: Your default credentials were not found
```
**Solution**: Set up Google Cloud authentication as described in Installation step 3.

### Permission Issues
```
Error: Permission denied
```
**Solution**: Ensure your account has the following IAM roles:
- Pub/Sub Editor
- BigQuery Data Editor
- BigQuery Job User

### Topic/Dataset Not Found
```
Error: Topic/Dataset does not exist
```
**Solution**: Run `python setup_project.py` to create required resources.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Google Cloud Platform for the infrastructure
- Indian Railway Catering and Tourism Corporation (IRCTC) for the use case inspiration