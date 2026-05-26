# 🚇 Chennai Saathi (சென்னை சாத்தி)

**Your AI-Powered Local Guide for Chennai**

An intelligent chatbot built with RAG (Retrieval-Augmented Generation) architecture that provides accurate information about Chennai Metro, restaurants, and tourist attractions using semantic search and local LLM inference.

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.33.0-FF4B4B.svg)](https://streamlit.io)
[![LangChain](https://img.shields.io/badge/LangChain-0.3.0-green.svg)](https://python.langchain.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

![Chennai Saathi Demo](https://via.placeholder.com/800x400/4CAF50/FFFFFF?text=Chennai+Saathi+Demo)
<!-- Replace with actual screenshot -->

---

## ✨ Features

- 🤖 **RAG-Powered Accuracy**: Retrieval-Augmented Generation eliminates AI hallucinations
- 🔍 **Semantic Search**: Find relevant information with natural language queries
- 🚇 **Metro Information**: Routes, timings, facilities, and station details
- 🍽️ **Restaurant Recommendations**: Cuisine-based search with ratings and prices
- 🏛️ **Tourist Attractions**: Timings, entry fees, and best visiting hours
- 💯 **100% Free**: Runs locally using Ollama (no API costs)
- 🎨 **Modern UI**: Clean, responsive Streamlit interface
- 📊 **Source Transparency**: View exact data sources used for each answer

---

## 🏗️ Architecture

User Query
↓
Sentence Transformer (Embeddings)
↓
FAISS Vector Search (Top-K Retrieval)
↓
Fact Extraction (JSON → Structured Data)
↓
LangChain Prompt Template
↓
Ollama (Llama 3.2 - 3B)
↓
Natural Language Response
