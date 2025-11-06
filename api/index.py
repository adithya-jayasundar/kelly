"""Vercel serverless function entry point for Kelly API

This file is the entry point for Vercel's serverless functions.
It imports the Flask app and exports it as 'handler'.
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import the Flask app
from app import app

# Export for Vercel
handler = app
