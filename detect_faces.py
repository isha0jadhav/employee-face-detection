import boto3
import json
import os

# Read values from environment variables
REGION = os.getenv("AWS_REGION")
BUCKET = os.getenv("S3_BUCKET")
IMAGE = "employee.jpg"

# AWS Clients
s3 = boto3.client("s3", region_name=REGION)
rekognition = boto3.client("rekognition", region_name=REGION)

print("Uploading image to S3...")

# Upload image
s3.upload_file(
    f"images/{IMAGE}",
    BUCKET,
    IMAGE
)

print("Upload Successful!")

print("Detecting Faces...")

response = rekognition.detect_faces(
    Image={
        "S3Object": {
            "Bucket": BUCKET,
            "Name": IMAGE
        }
    },
    Attributes=["ALL"]
)

faces = response["FaceDetails"]

print(f"\nNumber of Faces: {len(faces)}")

result = {
    "number_of_faces": len(faces),
    "faces": []
}

for index, face in enumerate(faces, start=1):

    confidence = round(face["Confidence"], 2)

    print(f"Face {index} Confidence: {confidence}%")

    result["faces"].append({
        "face": index,
        "confidence": confidence
    })

with open("result.json", "w") as file:
    json.dump(result, file, indent=4)

print("\nresult.json created successfully.")