#!/usr/bin/env python3
"""
Startup script for the Interview Prep Chatbot
This script checks dependencies and starts the Streamlit application
"""

import subprocess
import sys
import os
from pathlib import Path

def check_requirements():
    """Check if all required packages are installed"""
    try:
        import streamlit
        import langchain
        import openai
        import dotenv
        print("✅ All required packages are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing package: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def check_env_file():
    """Check if .env file exists and has API key"""
    env_path = Path(".env")
    if not env_path.exists():
        print("⚠️  .env file not found")
        print("Please copy .env.example to .env and add your OpenAI API key")
        return False
    
    # Load and check API key
    from dotenv import load_dotenv
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key or api_key == "your_openai_api_key_here":
        print("⚠️  OpenAI API key not configured")
        print("Please add your OpenAI API key to the .env file")
        return False
    
    print("✅ Environment configuration looks good")
    return True

def main():
    """Main startup function"""
    print("🎯 Starting Interview Prep Chatbot...")
    print("-" * 40)
    
    # Check requirements
    if not check_requirements():
        sys.exit(1)
    
    # Check environment
    if not check_env_file():
        print("\n📝 To get started:")
        print("1. Copy .env.example to .env")
        print("2. Get your OpenAI API key from https://platform.openai.com/api-keys")
        print("3. Add it to the .env file")
        print("4. Run this script again")
        sys.exit(1)
    
    print("\n🚀 Starting Streamlit application...")
    print("The app will open in your browser automatically")
    print("Press Ctrl+C to stop the application")
    print("-" * 40)
    
    # Start Streamlit
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"], check=True)
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error starting application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
