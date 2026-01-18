"""
Vercel serverless function entry point for FastAPI app.
"""
from app.main import app

# Vercel expects a handler function
handler = app

