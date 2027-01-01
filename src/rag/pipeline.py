from src.rag.generator import generate_answer
from src.rag.prompt_builder import build_rag_prompt
from src.rag.retriever import retrieve_context


def run_rag_pipeline(query):
    """Execute the complete RAG pipeline."""

    # Step 1: Retrieve relevant document chunks
    contexts = retrieve_context(query, n_results=5)

    # Step 2: Build the prompt using retrieved context
    prompt = build_rag_prompt(query, contexts)

    # Step 3: Generate an answer using the LLM
    answer = generate_answer(prompt)

    return {
        "question": query,
        "answer": answer,
        "sources": contexts
    }