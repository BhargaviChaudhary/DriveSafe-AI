# DriveSafe AI – Motor Insurance Policy Chatbot

## Project Overview

DriveSafe AI is an AI-powered motor insurance chatbot that answers customer questions using the Drive-Safe Essential and Drive-Safe Comprehensive policy documents.

It retrieves relevant policy information, generates customer-friendly answers using Google Gemini, and provides exact policy quotations to support its responses.

## Key Features

- **PDF-based Retrieval:** Extracts information from motor insurance policy PDFs.
- **AI-powered Responses:** Uses Google Gemini to generate clear and simple answers.
- **Conversation Memory:** Maintains previous conversation context using Streamlit session state.
- **Grounded Answers:** Answers questions using retrieved policy information only.
- **Source Verification:** Displays supporting policy quotations with page references.
- **Hallucination Control:** Clearly indicates when information is unavailable in the policy documents.
- **Deductible Calculations:** Explains combined compulsory and voluntary deductibles.

## Technology Stack

- Python
- Streamlit
- Google Gemini API
- PyMuPDF
- Requests
- Python-dotenv

## Project Structure

```text
DriveSafe-AI/
│
├── data/
│   ├── Drive-Safe-Comprehensive-Policy.pdf
│   └── Drive-Safe-Essential-Policy.pdf
│
├── logs/
├── app.py
├── chatbot.py
├── retrieval.py
├── config.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Architecture and Workflow

1. The customer enters a question through the Streamlit interface.
2. PyMuPDF extracts text from the policy PDF documents.
3. The retrieval module searches the extracted text for relevant policy information.
4. Retrieved policy content and previous conversation context are passed to Google Gemini.
5. Gemini generates a structured JSON response.
6. The application displays the answer, supporting quotation, and support status.

## Retrieval Method

The project uses keyword-based retrieval.

The customer's question is tokenized, common stop words are removed, and relevant policy pages are ranked according to the number of matching words.

The top matching policy sections are passed to the language model as context.

## Conversation Memory

Streamlit session state stores previous user and assistant messages. Previous conversation history is included in subsequent prompts to maintain conversational continuity.

## Hallucination Prevention

- The language model is instructed to use only retrieved policy information.
- Unsupported information must not be invented.
- Exact supporting policy quotations are requested.
- Unsupported questions return an empty source quotation and `is_supported: false`.
- The model uses a low temperature to encourage consistent responses.

## Error Handling

The Gemini API request includes retry handling for temporary server errors and rate limits. If the API remains unavailable, the application reports an error instead of silently returning an unsupported answer.

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd DriveSafe-AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment (Windows PowerShell)

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the API key

Create a `.env` file in the project root:

```text
GEMINI_API_KEY=your_gemini_api_key
```

Never upload your `.env` file or share your API key publicly.

### 6. Run the application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal.

## Testing

The chatbot was tested with questions covering:

- Compulsory deductibles for different engine capacities.
- Voluntary deductible and premium discounts.
- Combined compulsory and voluntary deductible calculations.
- Personal belongings and laptop theft exclusions.
- Availability of Zero Depreciation add-ons.
- Questions about information not present in the policy documents.

## Limitations and Future Improvements

- Current retrieval uses keyword matching and can be improved with semantic embeddings.
- Retrieval accuracy can be improved using smaller text chunks.
- More policy documents and insurance products can be added.
- Automated evaluation can be introduced to measure answer accuracy and retrieval quality.

## Author

Bhargavi Chaudhary

AI Engineering Intern – Technical Assignment