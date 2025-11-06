# Course Notes Chatbot

This project implements a chatbot that can answer questions based on your course notes using LlamaIndex, Faiss, and advanced language models.

## Setup Instructions

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Prepare Your Course Notes**
   - Place your course notes (text files, PDFs, etc.) in the `data` directory
   - Supported formats include: `.txt`, `.pdf`, `.docx`, `.md`

3. **Run the Chatbot**
   ```bash
   python src/chatbot.py
   ```

## How It Works

The chatbot uses the following technologies:
- **LlamaIndex**: For document processing and indexing
- **Faiss**: For efficient similarity search
- **Sentence Transformers**: For text embeddings

The system works by:
1. Loading and processing your course notes
2. Creating vector embeddings of the content
3. Using similarity search to find relevant information
4. Generating responses to your questions

## Usage

1. Start the chatbot
2. Type your question when prompted
3. Type 'quit' to exit

## Features

- Fast and efficient search through course materials
- Natural language understanding
- Context-aware responses
- Support for multiple document formats

## Project Structure

```
.
├── data/               # Your course notes go here
├── src/
│   └── chatbot.py     # Main chatbot implementation
├── requirements.txt    # Project dependencies
└── README.md          # This file
```

## Tips for Best Results

1. Organize your notes clearly in the data directory
2. Use clear, specific questions
3. Make sure your course notes are in a supported format
4. Keep your notes well-structured for better results