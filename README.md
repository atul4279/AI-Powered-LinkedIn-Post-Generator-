# AI-Powered LinkedIn Post Generator

An end-to-end Generative AI project that generates LinkedIn posts in a creator’s writing style using **Llama 3.2**, **LangChain**, **Groq Cloud**, and **Streamlit**.

The application analyzes previous LinkedIn posts, extracts metadata like tags, language, and post length, and then generates new posts using Few-Shot Learning and Prompt Engineering.

---

# Features

* AI-powered LinkedIn post generation
* English & Hinglish support
* Short / Medium / Long post generation
* Few-shot prompting using previous posts
* Streamlit UI
* Llama 3.2 inference via Groq
* Metadata extraction & tag normalization

---

# Tech Stack

* Python
* Llama 3.2
* LangChain
* Groq Cloud
* Streamlit
* Pandas
* JSON

---

# Project Workflow

```text
Raw Posts
   ↓
Metadata Extraction
   ↓
Tag Normalization
   ↓
Processed Dataset
   ↓
Few-Shot Retrieval
   ↓
Prompt Engineering
   ↓
Llama 3.2
   ↓
Generated LinkedIn Post
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/atul4279/AI-Powered-LinkedIn-Post-Generator-.git
cd AI-Powered-LinkedIn-Post-Generator-
```

## Create Virtual Environment

```bash
python -m venv venv
venv\\Scripts\\activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Setup Environment Variables

Create `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Get API key from:

```text
https://console.groq.com/keys
```

---

# Run Project

## Preprocess Data

```bash
python preprocess.py
```

## Run Streamlit App

```bash
streamlit run main.py
```

---

# AI Concepts Used

* Prompt Engineering
* Few-Shot Learning
* Structured JSON Output Parsing
* LangChain Chains
* LLM-based Metadata Extraction

---

# Future Improvements

* RAG Architecture
* Vector Database
* Multi-Creator Support
* Automatic LinkedIn Scraping
* Virality Prediction

---

# Author

## Atul Magare

GitHub:

```text
https://github.com/atul4279/AI-Powered-LinkedIn-Post-Generator-
```

⭐ Star the repository if you found it useful!
