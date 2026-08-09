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
