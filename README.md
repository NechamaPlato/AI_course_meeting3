# Language Learning Chatbot

A Streamlit-based language learning chatbot that helps users practice different languages through interactive conversations.

## Features

- Multi-language support (English, Spanish, Hebrew, French, German, Chinese, Portuguese)
- Customizable learning levels (Beginner, Intermediate, Advanced)
- Topic-focused conversations (Travel, Food, Business, Culture, etc.)
- Interactive chat interface
- Vocabulary testing functionality

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables in `.env` file

3. Run the application:
```bash
streamlit run meeting3_practice1/frontend.py
```

## Project Structure

- `meeting3_practice1/frontend.py` - Streamlit UI
- `meeting3_practice1/backend.py` - LLM integration
- `requirements.txt` - Python dependencies
- `.env` - Environment variables (not tracked)