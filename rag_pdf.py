import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# 1. Load API Key
load_dotenv()

print("1. Loading PDF...")
loader = PyPDFLoader("sample.pdf")
docs = loader.load()

print("2. Splitting text into chunks...")
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
splits = text_splitter.split_documents(docs)

print("3. Creating Embeddings & Storing in FAISS Vector DB...")
# embeddings = GoogleGenerativeAIEmbeddings(model="models/text-embedding-004")
embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
vectorstore = FAISS.from_documents(documents=splits, embedding=embeddings)

# 4. Create a Retriever (Searches top 3 relevant chunks)
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# 5. Initialize LLM and Prompt
# llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.3)
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0.3)

prompt = ChatPromptTemplate.from_template("""
You are a helpful assistant. Answer the user's question ONLY based on the provided context below.
If the answer is not present in the context, simply say "I cannot find this information in the provided PDF."

Context:
{context}

Question: {question}
""")

# Helper function to combine retrieved chunks into a single string
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

# 6. Build the RAG Chain (LCEL)
rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

print("\nPDF is ready! Ask any question about your PDF (type 'exit' to stop).\n")

# 7. Interactive Q&A Loop
while True:
    user_question = input("Ask Question: ")
    if user_question.lower() == "exit":
        print("Goodbye!")
        break
    
    answer = rag_chain.invoke(user_question)
    print(f"\nAnswer: {answer}\n")
