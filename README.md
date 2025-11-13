# AI-Powered Wikipedia Insight Generator 🧠

## 💡 Overview

The **AI-Powered Wikipedia Insight Generator** is a powerful command-line tool built to combat information overload by leveraging state-of-the-art Natural Language Processing (NLP) models. This project automates the entire process of knowledge extraction: searching Wikipedia, fetching the full article text, generating a concise abstractive summary, and extracting actionable key points, all with a single command.

## ✨ Features

* **Single-Command Execution:** Search, summarize, and save content instantly from the command line.
* **Intelligent Summarization:** Utilizes the **`facebook/bart-large-cnn`** model from the Hugging Face `transformers` library for high-quality, abstractive summarization.
* **Key Point Extraction:** Processes the summary to identify and list the most crucial takeaways from the article.
* **Robust Wikipedia Integration:** Handles complex Wikipedia searches, including disambiguation pages and common errors.
* **Output Management:** Saves the original article, the abstractive summary, and the key points to a single, neatly formatted `.txt` file.

## 🚀 Problem Solved

In today's fast-paced environment, manually reading long, dense Wikipedia articles for research or study is inefficient. This tool provides a solution by drastically cutting down research time, enabling students, researchers, and professionals to immediately grasp the core concepts of any topic without wading through supplementary information.

## 🛠️ Technology Stack

| Category | Technology | Purpose |
| :--- | :--- | :--- |
| **Language** | Python (3.8+) | Core programming language. |
| **NLP/AI** | Hugging Face `transformers` | Abstractive summarization via the BART model. |
| **Data Source** | `wikipedia` Library | Interface for fetching Wikipedia articles. |
| **Data Handling** | `PyTorch` / `TensorFlow` (Backend) | Required dependencies for the Transformers library. |

## ⚙️ Installation

To set up and run this project locally, follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/wikipedia-insight-generator.git](https://github.com/your-username/wikipedia-insight-generator.git)
    cd wikipedia-insight-generator
    ```

2.  **Create a virtual environment (Recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `.\venv\Scripts\activate`
    ```

3.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    # Assuming your requirements.txt lists: transformers, torch, wikipedia, nltk (if used for key point processing)
    ```

## 💻 Usage

Run the main script and follow the on-screen prompts:

```bash
python main.py
