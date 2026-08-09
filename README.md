# Client Intake Data Pipeline

A Python-based data engineering project that processes client form submissions from raw input to structured output.

The pipeline reads raw form submissions, cleans and validates the data, classifies each valid submission, writes the processed results to a CSV file, creates a category summary, and sends client notifications with retry and rate-limit handling.

The main focus of this project is building a small but reliable data pipeline that can handle malformed input, service failures, incomplete records, and file-writing issues without crashing.

---

## Project Overview

This project simulates a client intake workflow where form submissions are collected and processed through multiple stages.

Each submission contains:

- Name
- Email
- Role
- Message

The pipeline takes those raw records and processes them through several stages:


Raw Form Submissions
        ↓
Data Cleaning
        ↓
Validation
        ↓
Classification
        ↓
Processed CSV Output
        ↓
Category Summary
        ↓
Client Notification


# Main Goals

## The project focuses on:

Cleaning raw data
Handling malformed records
Validating input
Processing records in batches
Classifying form submissions
Storing structured output
Safely writing files
Retrying failed operations
Applying rate limits
Handling unexpected failures gracefully

## Features
Cleans raw form submission data
Removes unnecessary whitespace
Standardizes name formatting
Converts email addresses to lowercase
Skips blank or malformed rows
Skips records missing required fields
Handles invalid input without crashing
Classifies each lead into a category
Handles unreliable classifier responses
Retries failed classifications
Extracts JSON from responses containing extra text
Validates category values
Validates confidence scores
Uses a safe fallback when classification fails
Writes processed data to CSV
Uses temporary files to reduce the risk of data loss
Dynamically summarizes categories
Handles malformed summary rows
Sends client notifications through a mock send function
Retries failed notification attempts
Handles notification exceptions
Applies a rolling one-second rate limit
Tracks successful and failed notifications
Includes automated tests using pytest

# Data Engineering Concepts Used

This project includes several core data engineering concepts.

## Data Ingestion

Raw client form submissions are read from a source file and passed into the processing pipeline.

## Data Cleaning

Incoming data is normalized before further processing.

Examples include:

Trimming whitespace
Formatting names
Lowercasing emails
Skipping malformed records

## Data Validation

The pipeline checks whether incoming records are usable before processing them.

Invalid or malformed data is skipped or handled with fallback values.

## Data Transformation

Raw form submissions are transformed into structured records containing:

Name
Email
Role
Category
Confidence

## Batch Processing

Multiple client records are processed in one run.

The pipeline continues processing valid records even if individual records are malformed.

## Fault Tolerance

The code is designed to degrade gracefully when failures happen.

Examples include:

Malformed input
Missing fields
Invalid classifier output
Send failures
File-writing errors

## Retry Logic

Failed classification and notification attempts are retried instead of failing immediately.

## Rate Limiting

Notification attempts are restricted using a rolling one-second time window.

## Safe File Handling

Processed results are written to a temporary file before replacing the final output file.

## Data Aggregation

Processed records are summarized by category.

## Automated Testing

pytest is used to verify important pipeline behavior.
