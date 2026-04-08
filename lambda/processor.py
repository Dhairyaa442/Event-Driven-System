import json
import boto3
import os
import uuid
import time

s3 = boto3.client("s3")


BUCKET = os.environ["S3_BUCKET_NAME"]

def process_event(body):
    temp = body.get("temperature")
    humidity = body.get("humidity")

    anomaly = False
    reason = None

    if temp > 40:
        anomaly = True
        reason = "High temperature"
    elif temp < 18:
        anomaly = True
        reason = "Low temperature"
    elif humidity > 80:
        anomaly = True
        reason = "High humidity"

    result = {
        "device_id": body.get("device_id"),
        "temperature": temp,
        "humidity": humidity,
        "status": "anomaly" if anomaly else "normal",
        "reason": reason,
        "timestamp": body.get("timestamp")
    }

    if anomaly:
        #print(f"ALERT: {body.get('device_id')} → {reason}")
        print(f"Processed: {result['device_id']}")

    return result

def lambda_handler(event, context):
    results = []

    print("Received event:", json.dumps(event))  

    for record in event["Records"]:
        try:
            body = json.loads(record["body"])

            result = process_event(body)

            key = f"processed/{result['device_id']}/{result['timestamp']}.json"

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