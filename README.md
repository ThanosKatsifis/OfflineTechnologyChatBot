<img width="1376" height="768" alt="Gemini_Generated_Image_3k8w0a3k8w0a3k8w" src="https://github.com/user-attachments/assets/fb34e18c-04f7-497f-800f-465fc256ca1c" />


# 🛠️ TechnologyOfflineChatBot

An offline, AI-powered tech support assistant built using Python. It utilizes semantic search via sentence embeddings to understand user queries and instantly provide troubleshooting steps for PCs, Macs, smartphones, monitors, and networking issues.

---

## ✨ Features

* **Offline AI Semantic Search:** Powered by the `all-MiniLM-L6-v2` SentenceTransformer model, allowing it to understand the *intent* of your question rather than just matching exact keywords.
* **Confidence Scoring:** Displays a real-time match confidence score for every query submitted.
* **Fallback Intelligence:** Built-in thresholding prevents the bot from giving incorrect fixes if the question is out of scope.
* **Clean Dark-Mode GUI:** A custom, responsive user interface built using Tkinter.
* **Extensive Knowledge Base:** Pre-loaded with dozens of troubleshooting pairs covering GPUs, CPUs, iPhones, Androids, and basic greetings.

---
<img width="502" height="632" alt="Στιγμιότυπο οθόνης 2026-06-10 181707" src="https://github.com/user-attachments/assets/7bb1e2ad-c4a2-4cfa-8f3d-8bcd87e9e8c5" />

## 🚀 Getting Started

### Prerequisites

Make sure you have Python 3.8+ installed on your system. You will need to install the required libraries for sentence embeddings and matrix utilities.

### Installation

1. **Clone or Download** this repository to your local machine.
2. Open your terminal or command prompt in the project directory.
3. Install the required dependencies:

```bash
pip install sentence-transformers torch

```

> **Note:** Tkinter comes pre-installed with standard Python distributions. If you are on Linux and encounter an error, you can install it via `sudo apt-get install python3-tk`.

---

## 💻 Usage

To launch the chatbot application, run the Python script:

```bash
python TechnologyOfflineChatBot.py

```
<img width="502" height="632" alt="Στιγμιότυπο οθόνης 2026-06-10 181729" src="https://github.com/user-attachments/assets/3bfbb2fb-c531-4bdd-b6d2-6fe85b8e4a05" />


### Navigating the App

* **Ask a Question:** Type a tech issue into the input field at the bottom (e.g., *"my phone battery is dying fast"* or *"pc screen tearing"*) and hit **Enter** or click **Send**.
* **Confidence Tracker:** Look right above the bot's response to see how securely the AI matched your question to its knowledge base.
* **Clear Chat:** Use the red button at the bottom to wipe the session history clean and start fresh.

---

## ⚙️ Technical Blueprint

The application architecture relies on three primary components:

### 1. The Model

The application uses the **All-MiniLM-L6-v2** model. It converts text into dense vector representations (embeddings) that capture semantic meaning.

### 2. Semantic Matching Logic

When you input a sentence, the script calculates the **Cosine Similarity** between your input vector and all pre-calculated vectors in the database.

$$\text{Similarity} = \cos(\theta) = \frac{A \cdot B}{\|A\| \|B\|}$$

* **If Similarity $\ge$ 0.3:** The chatbot returns the solution tied to the highest-scoring match.
* **If Similarity $<$ 0.3:** The fallback mechanism triggers, politely stating it cannot reliably find a fix.

### 3. User Interface (`Tkinter`)

The UI handles thread-safe rendering of the conversation in a scrolling text field, complete with interactive buttons and custom dark-theme styling.

---

## 🛠️ Future Roadmap

* [ ] **Dynamic Knowledge Base:** Move the hardcoded `qa_pairs` array into an external JSON file or SQLite database for easy editing.
* [ ] **Custom Threshold Slider:** Add a settings menu to let users adjust the strictness (`THRESHOLD`) of the matching system.
* [ ] **Asynchronous Loading:** Implement threading to prevent the GUI from temporarily freezing while loading the model or encoding long text.

---

## 📄 License

This project is open-source !
