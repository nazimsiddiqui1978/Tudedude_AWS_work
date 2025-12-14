import boto3
from dotenv import load_dotenv
import os
# Load environment variables from .env file
load_dotenv()
# Retrieve AWS credentials from environment variables
aws_access_key_id = os.getenv('ACCESS_KEY_ID')
aws_secret_access_key = os.getenv('SECRET_ACCESS_KEY')

# Create an S3 resource
s3 = boto3.resource(
    's3',
    aws_access_key_id=aws_access_key_id,
    aws_secret_access_key=aws_secret_access_key
)
# List all S3 buckets
#for bucket in s3.buckets.all():  
   # print(bucket.name)
BUCKET_NAME='tudedude-jalun-98676' 
   #create a new S3 bucket
#s3.create_bucket(Bucket=BUCKET_NAME, CreateBucketConfiguration={'LocationConstraint': 'ap-south-1'})
#print("Bucket created successfully")
#delete the S3 bucket
s3.Bucket(BUCKET_NAME).delete()
print("Bucket deleted successfully")
                 