
# 🚀 Scalable Event-Driven IoT Processing System (AWS)

## 📌 Overview
Designed and implemented a **production-style, event-driven data pipeline** to process high-throughput IoT sensor streams using AWS serverless services. The system demonstrates **decoupled architecture, asynchronous processing, and real-time anomaly detection**—core patterns used in modern distributed systems at scale.

---

## 🎯 Problem
Real-world data systems must handle:
- Burst traffic from distributed devices  
- Low-latency processing requirements  
- Independent scaling of ingestion and computation  

Traditional synchronous architectures fail under these constraints due to tight coupling and resource bottlenecks.


## 💡 Solution
Built a **fully serverless, event-driven pipeline**:



IoT Sensors → FastAPI → SQS → Lambda → S3

- **Decoupled ingestion and processing** via message queue  
- **Elastic compute** using Lambda  
- **Durable, structured storage** in S3  

This design ensures **high availability, fault tolerance, and horizontal scalability**.

---

## 🏗️ Architecture Highlights
- FastAPI (Producer Layer)
  Handles incoming sensor data and pushes events to the queue  

- Amazon SQS (Buffer Layer)
  Absorbs traffic spikes and enables asynchronous processing  

- AWS Lambda (Compute Layer) 
  Stateless processing with automatic scaling  

- Amazon S3 (Storage Layer)  
  Stores processed results in a structured, query-friendly format  

---

## ⚙️ Key Features
- Real-time IoT event ingestion  
- Asynchronous, decoupled processing  
- Anomaly detection on streaming data  
- Serverless auto-scaling architecture  
- Structured, partitioned data storage  

---

## 🧠 Processing Logic (Anomaly Detection)
The system applies lightweight rule-based detection:

- Temperature > 40°C → **High temperature anomaly**
- Temperature < 18°C → **Low temperature anomaly**
- Humidity > 80% → **High humidity anomaly**

### Input Event

{
  "device_id": "sensor_3",
  "temperature": 42.5,
  "humidity": 85,
  "timestamp": 1710000000
}


### Processed Output

{
  "device_id": "sensor_3",
  "temperature": 42.5,
  "humidity": 85,
  "status": "anomaly",
  "reason": "High temperature",
  "timestamp": 1710000000
}

## 🔄 End-to-End Flow

1. Sensor data is sent to the FastAPI endpoint
2. Events are published to Amazon SQS
3. AWS Lambda is triggered automatically
4. Events are processed and anomalies are detected
5. Results are stored in Amazon S3

---

## 📈 Scalability & System Design

* SQS provides buffering and backpressure handling
* Lambda scales automatically with incoming events
* Stateless processing ensures fault tolerance
* Fully serverless → no infrastructure management

This architecture aligns with real-world systems used in:

* Streaming platforms
* Monitoring and observability systems
* Real-time analytics pipelines

---

## 🛠️ Tech Stack

* Python (FastAPI)
* AWS SQS
* AWS Lambda
* AWS S3
* Boto3

---

## 🚀 Engineering Impact

* Built a **distributed, event-driven system** from scratch
* Enabled **asynchronous processing for high-throughput workloads**
* Applied **cloud-native and serverless architecture principles**
* Designed a **scalable pipeline aligned with industry best practices**

---

## 🔮 Future Enhancements

* Dead Letter Queue (DLQ) for failure handling
* Real-time alerting via SNS
* Stream processing with Kinesis
* Visualization dashboard (Grafana / React)
* Data warehousing (Athena / Redshift)

---

## 📄 License

For educational and demonstration purposes.