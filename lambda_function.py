import json

def lambda_handler(event, context):
    response_data = {
        "status": "success",
        "message": "Hello from Serverless Function triggered by API Gateway!"
    }
    
    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(response_data)
    }

