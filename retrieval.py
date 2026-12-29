
import pymupdf
import re
from pathlib import Path

DATA_FOLDER = Path(__file__).parent / "data"


def load_policy_documents():
    documents = []

    for pdf_path in DATA_FOLDER.glob("*.pdf"):
        pdf = pymupdf.open(pdf_path)

        for page_number, page in enumerate(pdf, start=1):
            text = page.get_text("text").strip()

            if text:
                documents.append({
                    "policy": pdf_path.stem,
                    "page": page_number,
                    "text": text
                })

        pdf.close()

    return documents


def search_documents(query, documents, top_k=3):
    stop_words = {
        "what", "is", "the", "a", "an", "and",
        "for", "to", "my", "i", "if", "it",
        "would", "be", "can", "does", "do",
        "will", "have", "about", "there", "in",
        "on", "with", "of", "you", "your"
    }

    query_words = set(re.findall(r"\b\w+\b", query.lower()))
    query_words -= stop_words

    results = []

    for document in documents:
        text = document["text"].lower()

        matched_words = [
            word for word in query_words if word in text
        ]

        if matched_words:
            results.append({
                "policy": document["policy"],
                "page": document["page"],
                "text": document["text"],
                "score": len(matched_words),
                "matched_words": matched_words
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]


if __name__ == "__main__":
    documents = load_policy_documents()

    question = "What is the compulsory deductible for a 1600cc car?"

    results = search_documents(question, documents)

    print("\nCUSTOMER QUESTION:")
    print(question)

    print("\nRELEVANT POLICY INFORMATION:")

    for result in results:
        print("\nPolicy:", result["policy"])
        print("Page:", result["page"])
        print("Match score:", result["score"])
        print("Matched words:", result["matched_words"])
