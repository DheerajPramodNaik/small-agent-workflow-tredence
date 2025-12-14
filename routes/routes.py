import uuid
from fastapi import APIRouter, HTTPException
from graph.builder import build_summarization_graph
from graph.state import SummarizationState
from services.graphs import create_graph, graph_exists
from services.runs import save_run_state, get_run_state

compiled_graphs = {}

router = APIRouter()


@router.post("/graph/create/{graph_id}")
async def create_graph_api(graph_id: str):

    if not await graph_exists(graph_id):
        await create_graph(graph_id)

    compiled_graphs[graph_id] = build_summarization_graph()

    return {"graph_id": graph_id}


@router.post("/graph/run/{graph_id}")
async def run_graph(graph_id: str, initial_state: SummarizationState):
    if graph_id not in compiled_graphs:
        raise HTTPException(status_code=404, detail="Graph not loaded")

    run_id = str(uuid.uuid4())
    graph = compiled_graphs[graph_id]

    final_state = graph.invoke(initial_state)

    await save_run_state(
        graph_id=graph_id,
        run_id=run_id,
        state=final_state
    )

    return {
        "graph_id": graph_id,
        "run_id": run_id,
        "final_state": final_state
    }


@router.get("/graph/state/{run_id}")
async def get_state(run_id: str):
    data = await get_run_state(run_id)

    if not data:
        raise HTTPException(status_code=404, detail="Run not found")

    return data
