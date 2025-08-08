import os
from sentence_transformers import SentenceTransformer
import chromadb
from llama_cpp import Llama

# === CONFIGURATION ===
LEGAL_TEXT_DIR = "acts_text"  # Must be inside the same folder as this script
MODEL_PATH = "llama.cpp/models/model.gguf",# Your LLaMA GGUF model path
n_ctx=4096  # 👈 this tells llama.cpp to allow longer prompts
CHUNK_SIZE = 512
NUM_RESULTS = 3

# === STEP 1: Load legal text files ===
documents = []
if not os.path.exists(LEGAL_TEXT_DIR):
    raise FileNotFoundError(f"Directory not found: {LEGAL_TEXT_DIR}")

for fname in os.listdir(LEGAL_TEXT_DIR):
    if fname.endswith(".txt"):
        path = os.path.join(LEGAL_TEXT_DIR, fname)
        with open(path, "r", encoding="utf-8") as f:
            documents.append({"text": f.read(), "name": fname})

if not documents:
    raise ValueError(f"No .txt files found in {LEGAL_TEXT_DIR}")

# === STEP 2: Chunk the documents ===
def chunk_text(text, chunk_size=CHUNK_SIZE):
    words = text.split()
    return [" ".join(words[i:i + chunk_size]) for i in range(0, len(words), chunk_size)]

chunks = []
for doc in documents:
    for i, chunk in enumerate(chunk_text(doc["text"])):
        chunks.append({
            "text": chunk,
            "metadata": f"{doc['name']} [chunk {i}]"
        })

# === STEP 3: Embed and store chunks in ChromaDB ===
print("Embedding and storing chunks...")
model = SentenceTransformer("all-MiniLM-L6-v2")

chroma_client = chromadb.Client()
collection = chroma_client.get_or_create_collection("legal_docs")

# Clear collection if re-running
if len(collection.get()["ids"]) > 0:
    collection.delete(ids=collection.get()["ids"])

# Add chunks
for idx, chunk in enumerate(chunks):
    collection.add(
        documents=[chunk["text"]],
        embeddings=[model.encode(chunk["text"])],
        metadatas=[{"source": chunk["metadata"]}],
        ids=[str(idx)]
    )

# === STEP 4: Ask a legal question ===
query = input("\nAsk a legal question: ")
query_embedding = model.encode(query)

results = collection.query(
    query_embeddings=[query_embedding],
    n_results=NUM_RESULTS
)

context_chunks = results["documents"][0]
context = "\n---\n".join(context_chunks)

# === STEP 5: Use LLaMA to answer ===
print("\nGenerating answer using LLaMA...")

llm = Llama(
    model_path=MODEL_PATH,
    n_ctx=2048,
    n_threads=4  # Adjust based on your CPU
)

prompt = f"""You are a legal assistant. Use the context below to answer the user's question.

Context:
{context}

Question: {query}
Answer:"""

response = llm(prompt, max_tokens=256, stop=["\n"])
print("\nAnswer:", response["choices"][0]["text"].strip())
