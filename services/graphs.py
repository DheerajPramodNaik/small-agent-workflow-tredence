from datetime import datetime
from database.db import graphs_collection


async def create_graph(graph_id: str):
    document = {
        "graph_id": graph_id,
        "created_at": datetime.utcnow(),
    }
    await graphs_collection.insert_one(document)


async def graph_exists(graph_id: str) -> bool:
    return await graphs_collection.find_one(
        {"graph_id": graph_id}
    ) is not None
