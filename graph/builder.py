from langgraph.graph import StateGraph, END
from graph.state import SummarizationState
from graph import nodes


def build_summarization_graph():
    graph = StateGraph(SummarizationState)

    graph.add_node("split", nodes.split_text)
    graph.add_node("summarize", nodes.summarize_chunks)
    graph.add_node("merge", nodes.merge_summaries)
    graph.add_node("refine", nodes.refine_summary)

    graph.set_entry_point("split")

    graph.add_edge("split", "summarize")
    graph.add_edge("summarize", "merge")
    graph.add_edge("merge", "refine")

    def should_continue(state: SummarizationState):
        if len(state.refined_summary.split()) <= state.max_length:
            return END
        return "merge"

    graph.add_conditional_edges(
        "refine",
        should_continue
    )

    return graph.compile()
