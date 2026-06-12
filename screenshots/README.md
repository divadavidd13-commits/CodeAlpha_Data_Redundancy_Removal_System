# Data Redundancy Removal System

## Project Overview

A serverless cloud-based student registration system developed using AWS services. The system prevents duplicate student records and stores only unique entries in the database.

## AWS Services Used

- Amazon S3
- Amazon API Gateway
- AWS Lambda
- Amazon DynamoDB

## Architecture

User
↓
S3 Static Website
↓
API Gateway
↓
AWS Lambda
↓
DynamoDB

## Features

- Student Registration Form
- Duplicate Data Detection
- Cloud Database Storage
- Serverless Architecture

## Workflow

1. User enters student details.
2. The HTML form sends data to API Gateway.
3. Lambda checks DynamoDB for an existing email.
4. If email already exists:
   - Already Exist
5. Otherwise:
   - Student Added Successfully

## Task Requirements Satisfied

✔ Identify redundant data

✔ Validate new data against existing records

✔ Prevent duplicate entries

✔ Store only unique records

✔ Improve database accuracy and efficiency

## Conclusion

The system successfully prevents duplicate student records and stores only unique entries using AWS serverless services.
