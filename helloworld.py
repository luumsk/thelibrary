from qdrant_client import QdrantClient, models
from dotenv import load_dotenv
import os

load_dotenv()

QDRANT_URL=os.getenv("QDRANT_URL")
QDRANT_API_KEY=os.getenv("QDRANT_API_KEY")

# Connect to Qdrant cloud
client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)

# Create a collection
collection_name = "my_first_collection"

# client.create_collection(
#     collection_name=collection_name,
#     vectors_config=models.VectorParams(
#         size=4,
#         distance=models.Distance.COSINE
#     )
# )

# Retrieve collection information
collections = client.get_collections()
print("Existing collections:", collections)

# Add points to the collection
points = [
    models.PointStruct(
        id=1,
        vector=[0.1, 0.2, 0.3, 0.4], 
        payload={"category": "example"} 
    ),
    models.PointStruct(
        id=2,
        vector=[0.2, 0.4, 0.6, 0.8],
        payload={"category": "demo"}
    )
]

client.upsert(
    collection_name=collection_name,
    points=points
)

# Get collection information
collection_info = client.get_collection(collection_name)
print("Collection info:", collection_info)

# Run first similarity search
query_vector= [0.15, 0.25, 0.35, 0.45]
search_results = client.query_points(
    collection_name=collection_name,
    query=query_vector,
    limit=1
)

print("Search results:", search_results)