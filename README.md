# ✈️ Airport Security System – AWS Serverless Cloud Application

## 📌 Project Summary

The Airport Security System is a serverless cloud application built on Amazon Web Services (AWS) that automates luggage image analysis using cloud-native services. The system enables users to capture or upload a luggage image through a web interface, securely stores the image in Amazon S3, analyzes it using Amazon Rekognition, stores the detection results in Amazon DynamoDB, and sends real-time email notifications through Amazon SNS whenever a weapon-related object is detected.

The application is hosted on Amazon EC2, while Amazon API Gateway and AWS Lambda provide a fully automated backend for processing incoming requests. This project demonstrates how multiple AWS services can be integrated to create an event-driven, scalable, and reliable cloud solution for security monitoring.

## 🎯 Key Features
- 📷 Capture or upload luggage images from a web application.
- 🌐 REST API built using Amazon API Gateway.
- ⚡ Serverless image processing with AWS Lambda.
- 📦 Secure image storage using Amazon S3.
- 🔍 Object detection with Amazon Rekognition.
- 🗄️ Storage of image details, detected labels, confidence scores, and timestamps in Amazon DynamoDB.
- 📧 Real-time email notifications using Amazon SNS when a weapon-related object is detected.
- 🖥️ Interactive web interface hosted on Amazon EC2.
- ☁️ End-to-end integration of multiple AWS cloud services.

## 🏗️ Project Workflow

```text
User
   │
   ▼
Capture / Upload Image
   │
   ▼
Amazon API Gateway
   │
   ▼
AWS Lambda
   │
   ├── Store Image in Amazon S3
   ├── Analyze Image using Amazon Rekognition
   ├── Store Detection Results in Amazon DynamoDB
   └── Send Email Alert using Amazon SNS (if weapon detected)
   │
   ▼
Display Detection Result on Website
```

## ☁️ AWS Services Used & Their Roles

- **Amazon EC2**: Hosts the interactive web interface allowing users to upload or capture images.
- **Amazon API Gateway**: Acts as the REST API layer, receiving image payloads from the frontend and triggering backend processing.
- **AWS Lambda**: The serverless compute engine that processes requests, interacts with other AWS services, and contains the core business logic.
- **Amazon S3**: Securely stores the captured or uploaded luggage images.
- **Amazon Rekognition**: Analyzes images to detect objects and specifically identifies weapon-related labels based on a predefined list.
- **Amazon DynamoDB**: A NoSQL database that stores scan metadata, including image details, detected labels, confidence scores, and timestamps.
- **Amazon SNS**: Sends real-time email or SMS alerts to security personnel when prohibited items are detected.
- **AWS IAM**: Manages secure access and permissions for all integrated services.
- **Amazon CloudWatch**: Provides monitoring and logging for Lambda executions and API Gateway requests.

## 📁 Repository Structure

- `Airport_Security_System_Fixed.html` - The main web-based dashboard for security screening.
- `lambda.py` - The AWS Lambda function code that handles the backend processing and AWS service integrations.
- `Architecture Img.jpg` - High-level system architecture diagram.
- `photos/` - Contains sample bag images for testing the object detection.
- `screenshots/` - Contains UI snapshots and proof of AWS configurations (DynamoDB, S3, SNS).
- `Airport Security Video.mp4` - A demonstration video of the system in action.
- `.gitignore` - Ensures sensitive files like `.pem` keys are not pushed to the repository.

## 🎯 Learning Outcomes

This project provided hands-on experience in:
- Building serverless applications on AWS.
- Developing REST APIs with Amazon API Gateway.
- Integrating multiple AWS services into a single cloud workflow.
- Working with Amazon Rekognition for image analysis.
- Managing structured data using Amazon DynamoDB.
- Configuring real-time notifications with Amazon SNS.
- Hosting and deploying applications on Amazon EC2.
- Implementing secure IAM permissions and monitoring using CloudWatch.

## 🚀 Conclusion

The Airport Security System demonstrates how AWS services can be combined to build a practical cloud application for automated image analysis and notification workflows. By integrating Amazon EC2, API Gateway, AWS Lambda, Amazon S3, Amazon Rekognition, Amazon DynamoDB, Amazon SNS, IAM, and CloudWatch, the project showcases a complete end-to-end serverless architecture that emphasizes automation, scalability, and cloud service integration.

This project highlights practical experience in designing, deploying, and integrating AWS services to create a real-world cloud solution suitable for learning modern cloud application development.
