"""Vercel serverless function entry point for Kelly API

This file is the entry point for Vercel's serverless functions.
It imports the Flask app and exports it as 'handler'.
"""
import sys
import os

# Add parent directory to path
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

# Import the Flask app
from app import app

# Export for Vercel - both 'app' and 'handler' for compatibility
handler = app
application = app
