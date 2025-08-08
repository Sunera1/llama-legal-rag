# 📚 LLaMA Legal RAG 🇱🇰

LLaMA Legal RAG is a simple Retrieval-Augmented Generation (RAG) system built for searching Sri Lankan legal documents using open-source LLMs like LLaMA.

---

## 🧠 Features

- 🔍 Load local .gguf model via llama-cpp-python  
- 📄 Search Sri Lankan Acts stored in acts_text/  
- 🔒 Run entirely offline — no API keys needed  
- 🐍 Built with LangChain and Python  

---

## 🚀 Quick Start

1. Clone the repo

    ```bash
    git clone https://github.com/Sunera1/llama-legal-rag.git
    cd llama-legal-rag
    ```

2. Create virtual environment

    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

3. Install dependencies

    ```bash
    pip install -r requirements.txt
    ```

4. Add your .gguf model into your llama.cpp/models/ folder (not pushed to GitHub).

5. Run the app

    ```bash
    python main.py
    ```

---

## 📂 Folder Structure

```plaintext
llama-legal-rag/
├── acts_text/         # Text files of Sri Lankan laws
├── main.py            # Main code to run the RAG app
├── requirements.txt
├── .gitignore
├── README.md
└── llama.cpp/         # (Ignored) local model runner


📜 Legal Disclaimer
===================

The legal documents used are from public domain sources. This tool is experimental and not a substitute for professional legal advice.

🛠 Future Plans
===============

- 🗣 Sinhala/Tamil support  
- 🌐 Streamlit frontend  
- 🏷 Automatic tagging by legal topic
