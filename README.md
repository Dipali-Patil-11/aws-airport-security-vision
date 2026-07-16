# ✈️ Airport Security System
## 🚀 Real-World Serverless Cloud Application using AWS

## 📌 Project Overview

The Airport Security System is a serverless cloud-based application built on Amazon Web Services (AWS) that automates luggage image analysis for airport security.

Users can either capture an image using a camera or upload a luggage image through a web interface hosted on Amazon EC2. The uploaded image is securely processed using multiple AWS services to identify objects, detect weapon-related items, store analysis results, and send real-time security alerts.

This project demonstrates how different AWS services can be integrated into a complete cloud solution using an event-driven architecture.

## 🎯 Problem Statement

Airport security personnel often need to inspect thousands of luggage images every day. Manual inspection can be:
- Time-consuming
- Error-prone
- Difficult during peak hours
- Challenging for continuous monitoring

This project provides an automated cloud-based solution that analyzes uploaded luggage images and immediately notifies security personnel if a weapon-related object is detected.

## 💡 Solution

The application automatically:
- ✅ Receives luggage images from users
- ✅ Stores uploaded images securely in Amazon S3
- ✅ Detects objects using Amazon Rekognition
- ✅ Identifies weapon-related objects
- ✅ Stores image details and detection results in DynamoDB
- ✅ Sends instant email alerts using Amazon SNS
- ✅ Displays the detection result on the website

## ⚙️ Project Workflow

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
      ├──────────────► Amazon S3
      │                     │
      │                     ▼
      │             Amazon Rekognition
      │                     │
      │                     ▼
      │             Amazon DynamoDB
      │
      └──────────────► Amazon SNS
                             │
                             ▼
                     Email Notification
      ▼
Detection Result Displayed on Website
```

## ☁️ AWS Services Used

| AWS Service | Purpose |
|-------------|---------|
| **Amazon EC2** | Hosts the web application |
| **Amazon API Gateway** | Receives image upload requests |
| **AWS Lambda** | Processes uploaded images |
| **Amazon S3** | Stores uploaded images |
| **Amazon Rekognition** | Detects objects within images |
| **Amazon DynamoDB** | Stores image details and detection results |
| **Amazon SNS** | Sends email alerts for weapon detection |
| **IAM** | Provides secure access between AWS services |

## 🌟 Features
- 📷 Capture image using webcam
- 📁 Upload image from local system
- ☁️ Secure cloud image storage
- 🔍 Automatic object detection
- 🎯 Confidence score for detected objects
- 🚨 Weapon detection alerts
- 📧 Instant email notifications
- 🗄️ Automatic database storage
- 📊 Interactive web interface
- 🌐 Serverless cloud architecture

## 🖥️ Website Features
- Modern responsive UI
- Camera capture
- Image upload
- Image preview
- Upload progress
- Detection result
- Confidence scores
- Weapon status indicator

## 📂 Project Architecture

The complete architecture is shown below:

![Project Architecture](Architecture%20Img.jpg)

## 📊 Detection Result Example

**✅ Safe Image**
- Image Uploaded Successfully
- Detected Objects: Suitcase, Backpack, Bag
- **Status: SAFE** (No Weapon Detected)

**🚨 Weapon Detected**
- Image Uploaded Successfully
- Detected Objects: Knife, Backpack
- **Status: WEAPON DETECTED** (Email Alert Sent Successfully)

## 🗄️ DynamoDB Sample Record

| Attribute | Value |
|-----------|-------|
| Image Name | luggage1.jpg |
| Timestamp | 2026-07-07 |
| Weapon Detected | Yes |
| Labels | Knife, Bag |
| Confidence | 99.42% |

## 📧 SNS Email Notification

When a weapon-related object is detected, the system automatically sends an email containing:
- Image name
- Detected object
- Confidence score
- Detection timestamp

This enables a quick response from airport security personnel.

## 📁 Project Structure

```text
Airport-Security-System/
│── Airport_Security_System_Fixed.html  # Main web interface
│── lambda.py                           # AWS Lambda function code
│── README.md                           # Project documentation
│── Architecture Img.jpg                # Architecture diagram
│── Airport Security Video.mp4          # Demo video
│── photos/                             # Sample images for testing
│      ├── bag1.jpg
│      ├── bag2.jpg
│      └── bag3.jpg
│── screenshots/                        # Project screenshots
│      ├── UI.png
│      ├── Dynamo DB.png
│      ├── S3 Bucket.png
│      ├── SNS.png
│      ├── Weapon Detected.png
│      └── Weapon not detected.png
```

## 🚀 Technologies Used
- HTML5, CSS3, JavaScript
- Python
- AWS Lambda
- Amazon EC2
- Amazon API Gateway
- Amazon S3
- Amazon Rekognition
- Amazon DynamoDB
- Amazon SNS

## 📚 Learning Outcomes

Through this project, I gained practical experience in:
- Building serverless cloud applications
- Creating REST APIs with Amazon API Gateway
- Working with AWS Lambda functions
- Storing cloud data using Amazon S3
- Image analysis using Amazon Rekognition
- Managing NoSQL databases with DynamoDB
- Implementing real-time notifications with Amazon SNS
- Integrating multiple AWS services into a complete cloud workflow

## 🔮 Future Enhancements
- Multi-image upload support
- User authentication
- Security dashboard
- Detection history page
- Analytics dashboard
- Mobile application
- CloudWatch monitoring
- AWS CloudFormation deployment
- EventBridge automation
- CI/CD pipeline with AWS CodePipeline

## 📌 Conclusion

The Airport Security System demonstrates how multiple AWS services can be integrated to build a scalable, secure, and automated cloud application. By combining Amazon API Gateway, AWS Lambda, Amazon S3, Amazon Rekognition, Amazon DynamoDB, Amazon SNS, and Amazon EC2, the project provides an end-to-end workflow for automated luggage image analysis, secure cloud storage, object detection, real-time notifications, and centralized data management.

This project showcases practical cloud development skills and highlights how serverless architecture can be used to build efficient, event-driven applications for real-world scenarios.
