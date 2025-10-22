import json
import boto3
import os
import uuid
from datetime import datetime, timezone

dynamodb = boto3.resource('dynamodb')
TABLE_NAME = os.environ.get('CHAT_TABLE', 'ChatMessages')
table = dynamodb.Table(TABLE_NAME)

def lambda_handler(event, context):
    responses = []
    for record in event.get('Records', []):
        body = record.get('body', '')
        # Agar your SQS message ek JSON string hai to parse karo:
        try:
            msg = json.loads(body)
            content = msg.get('content', body)
            user_id = msg.get('user_id', 'anonymous')
        except Exception:
            content = body
            user_id = 'anonymous'

        message_id = str(uuid.uuid4())
        timestamp = datetime.now(timezone.utc).isoformat()

        item = {
            'message_id': message_id,
            'user_id': user_id,
            'content': content,
            'timestamp': timestamp
        }

        # Put item into DynamoDB
        try:
            table.put_item(Item=item)
            responses.append({'message_id': message_id, 'status': 'ok'})
            print(f"Saved message {message_id}")
        except Exception as e:
            # Important: agar put fail hua to handle karo (retry/log/Dead-Letter)
            print(f"Error saving message: {e}")
            # throw error to make Lambda fail if you want SQS to retry
            raise

    return {
        'statusCode': 200,
        'body': json.dumps(responses)
    }
