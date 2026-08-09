# Client Intake Data Pipeline

A Python-based data engineering project that processes client form submissions from raw input to structured output.

The pipeline cleans and validates incoming records, handles malformed data, classifies each submission, stores processed results in CSV format, summarizes the data, and sends client email notifications with retry and rate-limit handling.

## Pipeline Flow

Raw Form Submissions
→ Data Cleaning
→ Validation
→ Classification
→ Structured CSV Output
→ Summary
→ Client Email Notification

## Data Engineering Concepts Used

- Data ingestion from raw form submissions
- Data cleaning and normalization
- Schema and input validation
- Handling malformed records
- Fault-tolerant pipeline design
- Safe file writing
- Structured CSV output
- Data aggregation and summarization
- Retry logic
- Rate limiting
- Graceful error handling
- Automated testing with pytest
