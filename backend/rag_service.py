from pathlib import Path
import chromadb


# Location of our knowledge documents
KNOWLEDGE_DIR = Path(__file__).parent / "knowledge"

# Local ChromaDB storage
CHROMA_DIR = Path(__file__).parent / "chroma_db"

# Create ChromaDB client
client = chromadb.PersistentClient(path=str(CHROMA_DIR))

# Create or load our collection
collection = client.get_or_create_collection(
    name="customer_support_knowledge"
)


def load_documents():
    """
    Read all .txt files from the knowledge folder
    and store them in ChromaDB.
    """

    documents = []
    ids = []
    metadatas = []

    for file_path in KNOWLEDGE_DIR.glob("*.txt"):

        text = file_path.read_text(
            encoding="utf-8"
        )

        documents.append(text)

        ids.append(file_path.stem)

        metadatas.append({
            "source": file_path.name
        })

    if documents:
        collection.upsert(
            documents=documents,
            ids=ids,
            metadatas=metadatas
        )

    print(f"Loaded {len(documents)} knowledge documents.")


def search_knowledge(query: str, n_results: int = 2):
    """
    Search the knowledge base for information
    relevant to the customer's question.
    """

    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )

    documents = results.get("documents", [[]])[0]

    return documents


if __name__ == "__main__":
    load_documents()

    test_query = "How long do I have to request a refund?"

    results = search_knowledge(test_query)

    print("\n========== SEARCH RESULTS ==========\n")

    for i, result in enumerate(results, start=1):
        print(f"--- Result {i} ---")
        print(result[:1000])
        print()