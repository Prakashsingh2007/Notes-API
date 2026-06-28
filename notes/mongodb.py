from pymongo import MongoClient


client = MongoClient(
    "mongodb://localhost:27017/"
)


db = client["ai_notes"]


notes_collection = db["notes"]