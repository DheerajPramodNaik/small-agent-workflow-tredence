from graph.state import SummarizationState


def split_text(state: SummarizationState) -> SummarizationState:
    words = state.input_text.split()
    chunk_size = 50

    state.chunks = [
        " ".join(words[i:i + chunk_size])
        for i in range(0, len(words), chunk_size)
    ]
    return state


def summarize_chunks(state: SummarizationState) -> SummarizationState:
    summaries = []
    for chunk in state.chunks:
        summaries.append(" ".join(chunk.split()[:20]))
    state.chunk_summaries = summaries
    return state


def merge_summaries(state: SummarizationState) -> SummarizationState:
    state.merged_summary = " ".join(state.chunk_summaries)
    return state


def refine_summary(state: SummarizationState) -> SummarizationState:
    words = state.merged_summary.split()

    # Simple refinement: trim + clean
    state.refined_summary = " ".join(words[: state.max_length])
    return state
