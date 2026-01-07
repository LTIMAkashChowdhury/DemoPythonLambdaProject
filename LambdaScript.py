
import json
import boto3

sns_client = boto3.client('sns')
SNS_TOPIC_ARN = 'arn:aws:sns:ap-south-1:775426683081:document-upload-topic'

def lambda_handler(event, context):
    # Get uploaded file name
    file_name = event['Records'][0]['s3']['object']['key']
    
    # Create message
    message = f"A new document '{file_name}' was uploaded to S3."
    
    # Publish to SNS
    sns_client.publish(
        TopicArn=SNS_TOPIC_ARN,
        Message=message,
        Subject='New Document Uploaded'
    )
    
    return {
        'statusCode': 200,
        'body': json.dumps('Notification sent!')
    }
