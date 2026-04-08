import json
import boto3
import os
import uuid
import time

s3 = boto3.client("s3")


BUCKET = os.environ["S3_BUCKET_NAME"]

def process_event(body):
    time.sleep(0.5)  

    return {
        "id": body.get("id", str(uuid.uuid4())),
        "input": body,
        "status": "processed",
        "timestamp": time.time()
    }


def lambda_handler(event, context):
    results = []

    print("Received event:", json.dumps(event))  

    for record in event["Records"]:
        try:
            body = json.loads(record["body"])

            result = process_event(body)

            key = f"processed/{result['id']}.json"

            s3.put_object(
                Bucket=BUCKET,
                Key=key,
                Body=json.dumps(result),
                ContentType="application/json"
            )

            print(f"Processed: {result['id']}")  
            results.append(result)

        except Exception as e:
            print("Error processing record:", str(e))
            raise e  

    return {
        "statusCode": 200,
        "processed": len(results)
    }