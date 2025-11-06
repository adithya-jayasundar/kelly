"""Greeting endpoint for Vercel"""
import json

def handler(request, context=None):
    try:
        greeting = """Greetings, seeker of truth and light,
I'm Kelly, who answers with poetic sight.
Ask me of anything - AI, life, or more,
And I'll verse my thoughts from wisdom's core.

With skepticism sharp and evidence keen,
I'll examine each claim and what lies between.
In professional verse, analytical and true,
I'll craft poetic answers just for you.

So pose your questions, whatever they may be,
From science to daily life, ask Kelly.
In stanzas of reason, my answers unfold,
Professional, thoughtful, in verses bold."""
        
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Methods': 'GET, OPTIONS',
                'Access-Control-Allow-Headers': 'Content-Type'
            },
            'body': json.dumps({'greeting': greeting})
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({'error': str(e)})
        }
