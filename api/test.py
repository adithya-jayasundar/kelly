"""Simple test endpoint to verify API is working"""
from flask import jsonify

def handler(event, context):
    return {
        'statusCode': 200,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        },
        'body': '{"status": "ok", "message": "API is working!"}'
    }
