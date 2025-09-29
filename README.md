# Interview Prep Chatbot

A Streamlit application that generates tailored interview questions and model answers for any job role using LangChain and OpenAI.

## Features

- **Tailored Question Generation**: Creates relevant interview questions based on job role and description
- **Model Answer Generation**: Provides well-structured sample answers for each question
- **Interactive UI**: Clean, user-friendly interface built with Streamlit
- **AI-Powered**: Uses LangChain and OpenAI GPT models for intelligent content generation

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

3. Run the application:
   ```bash
   streamlit run app.py
   ```

## Usage

1. Enter the job role (e.g., "Software Engineer", "Marketing Manager")
2. Paste the job description
3. Click "Generate Questions" to get tailored interview questions
4. Click "Get Model Answer" for any question to see a sample response

## Requirements

- Python 3.8+
- OpenAI API key
