import json
import chromadb
from tqdm import tqdm  

#load your qas
with open('all_qas.json', 'r') as f:
    all_qas = json.load(f)

    #connecting to chromadb
    client = chromadb.PersistentClient()
    collection = client.get_or_create_collection(name="contexts")

 #now let's run the loop to add qas to chromadb
for i, qa in enumerate(all_qas[0:10]):
    question = qa['question']
   
 # finding 3 relevent contexts for each question
    results = collection.query(
         query_texts=[question],
         n_results=3
    )
  
     #let's print the results
    print(f"\n🔹 Question {i+1}: {question}")
    print("Top 3 relevant contexts found:")

    for j, context_text in enumerate(results['documents'][0]):
        print(f"\n\t\t Context {j+1}: (Length: {len(context_text)} chars)")
        print("\t\t" + context_text[:300] + "...")

    print("\n"+"="*80)


    with open('all_qas.json','r') as f:
        all_qas= json.load(f)
        
        client= chromadb.PersistentClient()
        collection= client.get_or_create_collection(name="contexts")


    for i, qa in enumerate(all_qas[0:1]):
        question= qa['question']

        results= collection.query(query_texts= [question],n_results=3)
            
            
        

 