
from app.services.vector_service import search_relevant_chunks
from app.services.prompt_service import build_rag_prompt
from app.services.llm_service import generate_answer


FALLBACK_ANSWER = "I couldn't find this information in the uploaded documents."


def answer_question(
    question: str,
    conversation_history: str = ""
) -> dict:

    results = search_relevant_chunks(question)

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]

    if not documents:
        return {
            "answer": FALLBACK_ANSWER,
            "sources": []
        }

    context = "\n\n".join(documents)

    prompt = build_rag_prompt(
        question=question,
        context=context,
        conversation_history=conversation_history
    )

    answer = generate_answer(prompt)

    if not answer or answer.strip().lower().startswith(
        FALLBACK_ANSWER.lower()
    ):
        return {
            "answer": FALLBACK_ANSWER,
            "sources": []
        }

    sources = list({
        metadata["filename"]
        for metadata in metadatas
        if metadata and metadata.get("filename")
    })

    return {
        "answer": answer,
        "sources": sources
    }
