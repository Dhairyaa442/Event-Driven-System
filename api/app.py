from fastapi import FastAPI
import boto3
import json
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Event Producer API")

session = boto3.Session(profile_name="new-account")

sqs = session.client(
    "sqs",
    region_name=os.getenv("AWS_REGION")
)

QUEUE_URL = os.getenv("SQS_QUEUE_URL")

@app.get("/")
def root():
    return {"status": "API is running"}

@app.post("/submit")
def submit_event(data: dict):
    response = sqs.send_message(
        QueueUrl=QUEUE_URL,
        MessageBody=json.dumps(data)
    )

    return {
        "status": "queued",
        "message_id": response.get("MessageId")
    }