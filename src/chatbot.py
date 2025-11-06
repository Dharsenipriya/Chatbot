from pathlib import Path
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss
import glob
import os

class CourseNotesBot:
    def __init__(self, notes_dir: str):
        """Initialize the chatbot with course notes directory."""
        # Load the model
        self.model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
        
        # Read and process documents
        self.documents = []
        for file_path in glob.glob(os.path.join(notes_dir, "*.txt")):
            with open(file_path, 'r', encoding='utf-8') as file:
                text = file.read()
                # Split text into chunks by paragraphs
                paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
                self.documents.extend(paragraphs)
        
        # Create FAISS index
        self.embeddings = self.model.encode(self.documents)
        self.dimension = self.embeddings.shape[1]
        self.index = faiss.IndexFlatL2(self.dimension)
        self.index.add(self.embeddings.astype('float32'))

    def find_most_relevant(self, query: str, k: int = 3) -> list:
        """Find the most relevant paragraphs for a query."""
        # Encode the query
        query_vector = self.model.encode([query])[0].astype('float32')
        
        # Search in the index
        distances, indices = self.index.search(query_vector.reshape(1, -1), k)
        
        return [self.documents[idx] for idx in indices[0]]

    def ask_question(self, question: str) -> str:
        """Ask a question to the chatbot."""
        try:
            # Get relevant passages
            relevant_docs = self.find_most_relevant(question)
            
            # Format the response
            response = "Based on your course notes:\n\n"
            for i, doc in enumerate(relevant_docs, 1):
                response += f"{i}. {doc}\n\n"
            
            return response
        except Exception as e:
            return f"Sorry, I encountered an error: {str(e)}"

def main():
    # Path to your course notes
    notes_dir = Path("data")
    
    # Initialize chatbot
    print("Initializing chatbot... This might take a moment.")
    chatbot = CourseNotesBot(str(notes_dir))
    
    print("Chatbot ready! Type 'quit' to exit.")
    
    # Interactive loop
    while True:
        question = input("\nYour question: ")
        
        if question.lower() == 'quit':
            break
            
        response = chatbot.ask_question(question)
        print(f"\n{response}")

if __name__ == "__main__":
    main()