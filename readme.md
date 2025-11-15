<h1>⚡ Agentic RAG Chatbot (Local RAG with Ollama)</h1>

This project is a fully local **Retrieval-Augmented Generation (RAG)** chatbot powered by **Ollama**, **LangChain**, and **Bright Data Scraper API**.  
It scrapes data, chunks text, generates embeddings, stores them in a local vector database (Chroma), and exposes a chatbot interface using Streamlit.

> 🔍 This implementation is adapted and customized from the tutorial by **Thomas Janssen (Tom’s Tech Academy)**, with additional improvements and modifications for my own learning, experimentation, and use cases.

---

## 📺 Original Tutorial Credit

I built this project by following and extending the tutorial from:

<a href="https://youtu.be/c5jHhMXmXyo">
  <img src="thumbnail_small.png" alt="Tom's Tech Academy YouTube Tutorial" width="220"/>
</a>

Full credit to **Thomas Janssen** for the foundation of this project.

---

## 🚀 Features

- Completely **local** RAG pipeline  
- Uses **Ollama** models (Llama 3.2, QMistral, etc.)  
- Scrapes live data using **Bright Data**  
- Generates embeddings using **OllamaEmbeddings**  
- Uses **ChromaDB** as vector store  
- Streamlit chatbot UI  
- Modular scripts: scraping → chunking → embeddings → chatbot  
- Easily customizable for new websites, PDFs, or any knowledge base  

---

## 🛠️ Prerequisites

- **Python 3.11+**  
- **Ollama installed**  
- **Bright Data API key** (for scraping step)  
- (Optional) OpenAI / Anthropic API keys if expanding to cloud LLMs  

---

## 📦 Installation

### 1. Clone your repository

```bash
git clone https://github.com/AshlinBangera/Agentic-Rag-Chatbot.git
cd Agentic-Rag-Chatbot
