import json
import boto3
import os
import base64
from decimal import Decimal
from datetime import datetime, timezone

# AWS Clients
s3 = boto3.client("s3")
rekognition = boto3.client("rekognition")
dynamodb = boto3.resource("dynamodb")
sns = boto3.client("sns")

# Environment Variables
BUCKET_NAME = os.environ["BUCKET_NAME"]
TABLE_NAME = os.environ["TABLE_NAME"]
SNS_TOPIC_ARN = os.environ["SNS_TOPIC_ARN"]

table = dynamodb.Table(TABLE_NAME)

# Weapon Labels
WEAPON_LABELS = [
    "Gun",
    "Weapon",
    "Knife",
    "Firearm",
    "Pistol",
    "Rifle",
    "Revolver",
    "Bomb",
    "Explosive",
    "Ammunition"
]


def lambda_handler(event, context):

    try:

        print("Received Event:")
        print(json.dumps(event))

        # Read API Gateway body
        body = json.loads(event["body"])

        filename = body["filename"]
        image_data = body["image"]

        # Decode Base64 Image
        image_bytes = base64.b64decode(image_data)

        # Upload image to S3
        s3.put_object(
            Bucket=BUCKET_NAME,
            Key=filename,
            Body=image_bytes,
            ContentType="image/jpeg"
        )

        print("Uploaded to S3")

        # Detect Labels
        response = rekognition.detect_labels(
            Image={
                "S3Object": {
                    "Bucket": BUCKET_NAME,
                    "Name": filename
                }
            },
            MaxLabels=20,
            MinConfidence=70
        )

        detected_labels = []
        weapon_detected = False

        for label in response["Labels"]:

            confidence = round(label["Confidence"],2)

            detected_labels.append({
                "Label": label["Name"],
                "Confidence": confidence
            })

            if label["Name"] in WEAPON_LABELS:
                weapon_detected = True

        timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

        # Store in DynamoDB
        table.put_item(
            Item={
                "ImageName": filename,
                "Timestamp": timestamp,
                "WeaponDetected": weapon_detected,
                "Labels":[
                    {
                        "Label":item["Label"],
                        "Confidence":Decimal(str(item["Confidence"]))
                    }
                    for item in detected_labels
                ]
            }
        )

        print("Stored in DynamoDB")

        # SNS Notification
        if weapon_detected:

            message=f"""
AIRPORT SECURITY ALERT

Weapon Detected

Image Name : {filename}

Detected Objects

"""

            for item in detected_labels:

                message += f"{item['Label']} ({item['Confidence']}%)\n"

            message += f"""

Time : {timestamp}

"""

            sns.publish(
                TopicArn=SNS_TOPIC_ARN,
                Subject="Airport Security Alert",
                Message=message
            )

            print("SNS Sent")

        return {

            "statusCode":200,

            "headers":{

                "Access-Control-Allow-Origin":"*",
                "Access-Control-Allow-Headers":"*",
                "Access-Control-Allow-Methods":"*"

            },

            "body":json.dumps({

                "success":True,
                "weaponDetected":weapon_detected,
                "labels":detected_labels,
                "image":filename

            })

        }

    except Exception as e:

        print("ERROR:",str(e))

        return{

            "statusCode":500,

            "headers":{

                "Access-Control-Allow-Origin":"*"

            },

            "body":json.dumps({

                "success":False,
                "error":str(e)

            })

        }
