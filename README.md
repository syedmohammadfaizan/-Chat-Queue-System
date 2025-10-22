# Simple Chat Queue System (AWS SQS + Lambda + DynamoDB)

## Project Overview
This project demonstrates a **serverless, event-driven chat processing system** on AWS. It stores and processes user chat messages asynchronously using **Amazon SQS**, **AWS Lambda**, and **Amazon DynamoDB**.

**Flow:**
1. User sends a message → stored in **SQS queue**.  
2. **Lambda function** triggers automatically to process the message.  
3. Processed message is saved into **DynamoDB** for persistence and future analytics.

---

## AWS Services Used
- **Amazon SQS** – Reliable message queue for storing incoming chat messages.  
- **AWS Lambda** – Serverless function to process messages asynchronously.  
- **Amazon DynamoDB** – NoSQL database to store chat messages with `message_id`, `user_id`, `content`, and `timestamp`.  
- **CloudWatch Logs** – For monitoring Lambda execution and debugging.

---

## Features
- **Asynchronous message processing**  
- **Serverless architecture** (no EC2 required)  
- **Highly scalable and reliable**  
- **Easy to extend** for analytics or real-time chat applications

---

## Setup Instructions

### 1. Create SQS Queue
- Go to AWS Console → SQS → Create Queue  
- Name: `ChatMessageQueue`  
- Type: Standard Queue

### 2. Create DynamoDB Table
- AWS Console → DynamoDB → Create Table  
- Table Name: `ChatMessages`  
- Primary Key: `message_id` (String)  
- Optional: GSI on `user_id` for querying by user

### 3. Create Lambda Function
- AWS Console → Lambda → Create Function → Author from Scratch  
- Runtime: Python 3.11 (or Node.js)  
- Attach Execution Role with permissions:
  - `AmazonSQSFullAccess`
  - `AmazonDynamoDBFullAccess` (or least privilege)

### 4. Connect SQS to Lambda
- Lambda → Configuration → Triggers → Add Trigger → Select SQS → Choose `ChatMessageQueue` → Enable

Linkedin Link: https://www.linkedin.com/posts/md-faizan-bb9998234_aws-lambda-sqs-activity-7386800304647823360-WPl9?utm_source=share&utm_medium=member_desktop&rcm=ACoAADqFwb0B3mY-3tfXzS8MUobP_65azcolSNo
