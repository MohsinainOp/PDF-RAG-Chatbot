
# ==========================================
# PDF RAG CHATBOT
# LangChain + Gemini + Streamlit
# ==========================================

import os
import tempfile

import streamlit as st
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import (
    GoogleGenerativeAIEmbeddings,
    ChatGoogleGenerativeAI
)
from langchain_community.vectorstores import InMemoryVectorStore

# ==========================================
# STEP 1: LOAD ENVIRONMENT VARIABLES
# ==========================================

GOOGLE_API_KEY = "Your-API-key"
# ==========================================
# STEP 2: STREAMLIT PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="PDF RAG Chatbot",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Chat With Your PDF")
st.write("Upload your PDF and ask questions about its content.")

if not GOOGLE_API_KEY:
    st.error("Google API key not found. Please configure your .env file.")
    st.stop()

# ==========================================
# STEP 3: INITIALIZE SESSION STATE
# ==========================================

if "vector_db" not in st.session_state:
    st.session_state.vector_db = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "uploaded_file_name" not in st.session_state:
    st.session_state.uploaded_file_name = None

# ==========================================
# STEP 4: CREATE DOCUMENT PROCESS FUNCTION
# ==========================================

def document_process(path):

    loader = PyPDFLoader(path)

    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)

    return chunks


# ==========================================
# STEP 5: CREATE EMBEDDINGS
# ==========================================

embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-2",
    google_api_key="Your-API-key"
)

# ==========================================
# STEP 6: INITIALIZE GEMINI LLM
# ==========================================

llm = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    google_api_key="Your-API-key",
    temperature=0
)

# ==========================================
# STEP 7: PDF UPLOAD SECTION
# ==========================================

uploaded_file = st.file_uploader(
    "Upload your PDF file",
    type=["pdf"]
)

if uploaded_file:

    # Process only when a new file is uploaded
    if st.session_state.uploaded_file_name != (
        uploaded_file.name
    ):

        with st.spinner("Processing your PDF..."):

            try:

                # Save uploaded PDF temporarily
                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".pdf"
                ) as temp_file:

                    temp_file.write(uploaded_file.getvalue())

                    temp_path = temp_file.name

                try:

                    # Load and split PDF
                    docs = document_process(temp_path)

                    if not docs:
                        st.error("No readable text found in PDF.")
                        st.stop()

                    # Create vector database
                    vector_db = InMemoryVectorStore.from_documents(
                        documents=docs,
                        embedding=embeddings
                    )

                    # Save in Streamlit session
                    st.session_state.vector_db = vector_db

                    st.session_state.uploaded_file_name = (
                        uploaded_file.name
                    )

                    st.session_state.chat_history = []

                    st.success(
                        f"PDF processed successfully! "
                        f"Total chunks: {len(docs)}"
                    )

                finally:

                    # Delete temporary PDF
                    if os.path.exists(temp_path):
                        os.remove(temp_path)

            except Exception as e:

                st.error(f"PDF processing error: {e}")


# ==========================================
# STEP 8: USER QUESTION SECTION
# ==========================================

if st.session_state.vector_db is not None:

    st.divider()

    st.subheader("💬 Ask Questions")

    query = st.chat_input(
        "Ask something about your PDF..."
    )

    if query:

        # Display user question
        st.session_state.chat_history.append(
            {"role": "user", "content": query}
        )

        with st.spinner("Finding the answer..."):

            # Similarity search
            documents = st.session_state.vector_db.similarity_search(
                query=query,
                k=3
            )

            # Create context
            context = "\n\n".join(
                doc.page_content for doc in documents
            )

            # Create prompt
            prompt = f"""
You are a helpful PDF assistant.

Answer the question using ONLY the provided context.

If the answer is not available in the context,
clearly say that the information is not available
in the uploaded PDF.

Context:
{context}

Question:
{query}

Answer:
"""

            # Generate answer
            response = llm.invoke(prompt)

            answer = response.content

            # Handle structured response if returned
            if isinstance(answer, list):
                answer = "\n".join(
                    item.get("text", "")
                    for item in answer
                    if isinstance(item, dict)
                )

            # Save assistant response
            st.session_state.chat_history.append(
                {"role": "assistant", "content": answer}
            )

    # ======================================
    # STEP 9: DISPLAY CHAT HISTORY
    # ======================================

    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

else:

    st.info("Please upload a PDF to start chatting.")
