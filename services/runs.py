from datetime import datetime
from database.db import runs_collection


async def save_run_state(graph_id: str, run_id: str, state: dict):
    document = {
        "graph_id": graph_id,
        "run_id": run_id,
        "state": state,
        "created_at": datetime.utcnow(),
    }
    await runs_collection.insert_one(document)


async def get_run_state(run_id: str):
    return await runs_collection.find_one(
        {"run_id": run_id},
        {"_id": 0}
    )
