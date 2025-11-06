"""Simple test endpoint to verify API is working"""
import json

def handler(request, context=None):
    return {
        'statusCode': 200,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        },
        'body': json.dumps({
            'status': 'ok', 
            'message': 'API is working!',
            'request_keys': list(request.keys()) if isinstance(request, dict) else str(type(request))
        })
    }
