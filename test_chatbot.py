from retrieval import load_policy_documents, search_documents
from chatbot import generate_answer

# Load policy PDFs
documents = load_policy_documents()

# Customer question
question = "If I choose the ₹2,500 voluntary deductible, would that be in addition to the compulsory deductible for my 2200cc car?"

# Find relevant policy information
retrieved_documents = search_documents(question, documents)

# Generate AI answer
answer = generate_answer(question, retrieved_documents)

# Display result
print("\nDRIVESAFE AI RESPONSE")
print("---------------------")
print("Reply:", answer["reply"])
print("Source Quote:", answer["source_quote"])
print("Supported:", answer["is_supported"])