# install git then pip install llama-cpp-python

import os
import asyncio
import streamlit as st
from dotenv import load_dotenv
from PyPDF2 import PdfReader

from langchain.text_splitter import CharacterTextSplitter
from langchain.memory.buffer import ConversationBufferMemory
from langchain.chains import ConversationalRetrievalChain

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.llms import LlamaCpp

from htmlTemplates import css, bot_template, user_template

# Configure logs
os.environ["LOGURU_LEVEL"] = "ERROR"

# Fix asyncio for Windows
try:
    asyncio.get_running_loop()
except RuntimeError:
    asyncio.set_event_loop(asyncio.new_event_loop())

def get_pdf_text(pdf_docs):
    text = ""
    for pdf in pdf_docs:
        pdf_reader = PdfReader(pdf)
        for page in pdf_reader.pages:
            text += page.extract_text()
    return text

def get_text_chunks(text):
    text_splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    return text_splitter.split_text(text)

import os

# Set Hugging Face cache to a custom folder (e.g., in your working directory)
os.environ["HF_HOME"] = os.path.abspath("hf_cache")
os.environ["TRANSFORMERS_CACHE"] = os.path.abspath("hf_cache/transformers")
os.environ["HF_DATASETS_CACHE"] = os.path.abspath("hf_cache/datasets")

def get_vectorstore(text_chunks):
    embeddings = HuggingFaceEmbeddings(model_name="intfloat/e5-base-v2")
    return FAISS.from_texts(texts=text_chunks, embedding=embeddings)

#     embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
#     embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-mpnet-base-v2")
#     embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")
#     embeddings = HuggingFaceEmbeddings(model_name="thenlper/gte-small")

# def get_vectorstore(text_chunks):
#     embeddings = HuggingFaceEmbeddings(
#         model_name="sentence-transformers/multi-qa-mpnet-base-dot-v1",
#         encode_kwargs={'normalize_embeddings': True}
#     )
#     return FAISS.from_texts(texts=text_chunks, embedding=embeddings)

def get_conversation_chain(vectorstore):
    llm = LlamaCpp(
        model_path="E:/ask-multiple-pdfs/mistral-7b-instruct-v0.1.Q4_K_M.gguf",  # Adjust path if needed
        temperature=0.5,
        max_tokens=512,
        n_ctx=2048,
        top_p=0.95,
        verbose=False
    )

    memory = ConversationBufferMemory(memory_key='chat_history', return_messages=True)

    return ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=vectorstore.as_retriever(),
        memory=memory
    )

def handle_userinput(user_question):
    response = st.session_state.conversation.invoke({'question': user_question})
    st.session_state.chat_history = response['chat_history']

    for i, message in enumerate(st.session_state.chat_history):
        if i % 2 == 0:
            st.write(user_template.replace("{{MSG}}", message.content), unsafe_allow_html=True)
        else:
            st.write(bot_template.replace("{{MSG}}", message.content), unsafe_allow_html=True)

def main():
    load_dotenv()
    st.set_page_config(page_title="Chat with multiple PDFs", page_icon=":books:")
    st.write(css, unsafe_allow_html=True)

    if "conversation" not in st.session_state:
        st.session_state.conversation = None
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = None

    st.header("Chat with multiple PDFs :books:")
    user_question = st.text_input("Ask a question about your documents:")
    if user_question and st.session_state.conversation:
        handle_userinput(user_question)

    with st.sidebar:
        st.subheader("Your documents")
        pdf_docs = st.file_uploader("Upload your PDFs here and click on 'Process'", accept_multiple_files=True)
        if st.button("Process"):
            with st.spinner("Processing"):
                raw_text = get_pdf_text(pdf_docs)
                text_chunks = get_text_chunks(raw_text)
                vectorstore = get_vectorstore(text_chunks)
                st.session_state.conversation = get_conversation_chain(vectorstore)

if __name__ == '__main__':
    main()