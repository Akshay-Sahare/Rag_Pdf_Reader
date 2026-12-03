# Chat with Your PDF (RAG Application)

Ever had a massive PDF and just wanted to ask it a quick question instead of scrolling through dozens of pages? That’s exactly what this project does. 

`rag_pdf.py` is a lightweight, terminal-based AI assistant that reads your PDF and answers your questions based *only* on what is written inside that document. No made-up facts, no outside guesses—just straight answers from your file.

---

## How It Works (Under the Hood)

1. **Reads the PDF:** Loads `sample.pdf` and extracts all the text.
2. **Breaks it Down:** Splits the text into smaller, overlapping chunks so the AI doesn't lose context between paragraphs.
3. **Creates Memory:** Converts those text chunks into vector embeddings using Google's Gemini embedding model and stores them locally in a FAISS database.
4. **Finds Answers:** When you ask a question, it grabs the top 3 most relevant chunks from the PDF and passes them to the Gemini LLM to write a clear, accurate response.

---

## What You Need to Run This

* **Python 3.10** or higher
* A free **Google Gemini API Key** (from Google AI Studio)
* **Libraries used:** LangChain, Google Generative AI, FAISS, PyPDF, and `python-dotenv`

---

## Quick Setup Guide

Follow these steps to get it running on your machine:

### 1. Clone the project
```bash
git clone <your-github-repo-url>
cd <your-project-folder-name>
```

### 2. Set up a virtual environment
It's always good practice to keep dependencies isolated:

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install the required packages
```bash
pip install langchain-community langchain-core langchain-text-splitters langchain-google-genai faiss-cpu pypdf python-dotenv
```

### 4. Add your API Key
Create a new file named `.env` in the main folder and paste your Gemini API key inside like this:
```env
GOOGLE_API_KEY="your_actual_api_key_here"
```

### 5. Drop in your PDF
Place any PDF you want to query inside the project folder and rename it to `sample.pdf` (or simply change the filename inside `rag_pdf.py`).

---

## Running the App

Start the script from your terminal:
```bash
python rag_pdf.py
```

Once the embeddings are ready, just type your question and hit Enter!

```text
1. Loading PDF...
2. Splitting text into chunks...
3. Creating Embeddings & Storing in FAISS Vector DB...

PDF is ready! Ask any question about your PDF (type 'exit' to stop).

Ask Question: What are the key takeaways from chapter 2?

Answer: Based on the document, chapter 2 focuses on...

Ask Question: exit
Goodbye!
```

---

## Folder Structure

```text
├── rag_pdf.py          # The main Python script
├── sample.pdf          # Your target PDF file
├── .env                # Stores your secret API key (keep this private!)
├── .gitignore          # Tells Git which files to ignore
└── README.md           # You are reading it!
```

---

## What's Next?
Right now, this runs purely in the command line. Some ideas I plan to explore next:
* Saving the FAISS index locally so it doesn't have to re-process the PDF every time I run the script.
* Wrapping this logic into a **FastAPI** backend or a simple **Streamlit** UI.
* Adding support to query multiple PDFs at once.
