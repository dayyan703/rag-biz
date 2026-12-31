from src.vector_store.chroma_store import search_documents


def retrieve_context(query, n_results=3):
    """Retrieve relevant document chunks for a user query."""

    results = search_documents(
        query=query,
        n_results=n_results
    )

    retrieved_context = []

    for i in range(len(results["ids"][0])):
        context_item = {
            "content": results["documents"][0][i],
            "metadata": results["metadatas"][0][i],
            "distance": results["distances"][0][i]
        }

        retrieved_context.append(context_item)

    return retrieved_context