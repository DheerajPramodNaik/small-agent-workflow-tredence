from motor.motor_asyncio import AsyncIOMotorClient
import os

MONGO_URI = "mongodb://localhost:27017/"
DB_NAME = "agent_workflow_engine"

client = AsyncIOMotorClient(MONGO_URI)
db = client[DB_NAME]

graphs_collection = db["graphs"]
runs_collection = db["runs"]
