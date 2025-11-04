# question_answer.py

import json
import chromadb
from tqdm import tqdm

# --- 1. Load the Consolidated QA data ---
# This file was created by your ingest.py script
try:
    with open('all_qas.json', 'r') as f:
        all_qas = json.load(f)
except FileNotFoundError:
    print("Error: 'all_qas.json' not found. Please run ingest.py first.")
    exit()

# --- 2. Setup ChromaDB (MUST match ingest.py) ---
# Use the PersistentClient to connect to the saved database
client = chromadb.PersistentClient("./chroma_db") 
collection = client.get_or_create_collection(name="contexts")

# --- 3. Run the Retrieval Loop ---
print("\n" + "="*80)
print("Starting RAG Retrieval Test...")
print("="*80 + "\n")

# Process only the first few QA pairs for testing (e.g., first 10)
for i, qa in enumerate(all_qas[0:10]):
    # Extract the question for the query
    question = qa['question']
    
    # Finding 3 relevant contexts for each question
    results = collection.query(
        query_texts=[question],
        n_results=3
    )

    # --- 4. Print the Results (Corrected Logic) ---
    print(f"\n[Q {i+1}]: {question}")
    print("Top 3 relevant contexts found:")

    # Iterate over the documents. results['documents'] is a list of lists.
    # [0] accesses the list of documents for the *first* query.
    # We use 'context_text' to avoid confusion with the loop variable 'results'
    for j, context_text in enumerate(results['documents'][0]):
        
        # Check if the document is empty (as in your previous error)
        if not context_text:
            context_snippet = "[ERROR: Document is empty or was stored incorrectly. Re-run ingest.py!]"
            length = 0
        else:
            length = len(context_text)
            # Create a snippet for clean printing
            context_snippet = context_text[:300].replace('\n', ' ') + "..."
            
        print(f"\n\t\tContext {j+1}: (Length: {length} chars)")
        print(f"\t\t" + context_snippet)

    print("\n" + "*"*80 + "\n")
