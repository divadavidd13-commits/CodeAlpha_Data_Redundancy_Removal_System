import boto3
import json

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('students-data')

def lambda_handler(event, context):

    body = json.loads(event['body'])

    email = body['email']
    name = body['name']
    department = body['department']
    age = body['age']

    response = table.get_item(
        Key={
            'email': email
        }
    )

    if 'Item' in response:
        return {
            'statusCode': 200,
            'body': json.dumps({
                'message': 'Already Exist'
            })
        }

    table.put_item(
        Item={
            'email': email,
            'name': name,
            'department': department,
            'age': age
        }
    )

    return {
        'statusCode': 200,
        'body': json.dumps({
            'message': 'Student Added Successfully'
        })
    }

