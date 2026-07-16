# CheckPoint Vision: AI-Powered Airport Security System

CheckPoint Vision is an intelligent, serverless cloud application designed for airport security screening. It leverages Amazon Web Services (AWS) to analyze live camera feeds or uploaded x-ray/baggage images in real-time to detect prohibited items (e.g., weapons) and instantly alert security personnel.

## 🚀 Architecture & Project Flow

The system operates entirely on AWS serverless technologies for high availability, scalability, and security.

1. **Frontend Interface (UI)**: 
   - Built with HTML, CSS, and vanilla JavaScript (`Airport_Security_System_Fixed.html`).
   - Allows operators to capture a live webcam frame or upload a baggage scan.
   - Sends the image payload to an AWS API Gateway endpoint.

2. **Backend Processing (AWS Lambda & API Gateway)**:
   - **API Gateway** receives the HTTP request and triggers the Lambda function.
   - **AWS Lambda** processes the image and invokes **Amazon Rekognition** to detect objects and prohibited items (like weapons) in the baggage.

3. **Database & Storage**:
   - **Amazon S3**: Stores the scanned images for auditing and machine learning retraining purposes.
   - **Amazon DynamoDB**: Logs scan metadata, including Scan ID, timestamp, and detection results for compliance and record-keeping.

4. **Alerting System (AWS SNS)**:
   - If Amazon Rekognition detects a weapon, AWS Lambda triggers an **Amazon Simple Notification Service (SNS)** topic.
   - SNS immediately dispatches an alert (SMS/Email) to designated security officers for escalation.

## 📁 Repository Structure

- `Airport_Security_System_Fixed.html` - The main web-based dashboard for security screening.
- `Architecture Img.jpg` - High-level system architecture diagram.
- `photos/` - Contains sample bag images (`bag1.jpg`, `bag2.jpg`, etc.) for testing the object detection.
- `screenshots/` - Contains UI snapshots and proof of AWS configurations (DynamoDB, S3, SNS).
- `Airport Security Video.mp4` - A demonstration video of the system in action.
- `AirportSecurity.pem` - Key pair (if applicable for deployment/bastion hosts).

## 💡 Suggested Repository Names

When pushing this project to GitHub, consider these professional repository names:
- `aws-airport-security-vision`
- `checkpoint-vision-rekognition`
- `smart-baggage-scanner-aws`
- `serverless-airport-security`
