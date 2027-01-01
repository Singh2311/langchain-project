# LangChain AI Chatbot 🤖

A simple AI-powered chatbot built using **Python, LangChain, and OpenAI**. This project demonstrates how to integrate an LLM with LangChain using prompt templates and LCEL (LangChain Expression Language).

## 🚀 Features

- AI-powered conversational responses.
- Integration with OpenAI GPT models.
- Reusable prompt templates using `ChatPromptTemplate`.
- Chain execution using LangChain LCEL.
- Interactive command-line interface.
- Secure API key management using environment variables.

## 🛠️ Tech Stack

- **Python** – Programming language
- **LangChain** – LLM application framework
- **OpenAI** – Language model provider
- **Python-dotenv** – Environment variable management

## 📁 Project Structure

```text
langchain-chatbot/
│
├── main.py
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/langchain-chatbot.git
cd langchain-chatbot
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

Activate the environment:

**macOS / Linux**
```bash
source venv/bin/activate
```

**Windows**
```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Key

Create a `.env` file in the project root directory.

```env
OPENAI_API_KEY=your_openai_api_key
```

Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys).

### 5. Run the application

```bash
python main.py
```

## 💬 Example Usage

```text
You: What is LangChain?

AI: LangChain is a framework that helps developers
build applications powered by large language models.

You: Explain Python in simple words.

AI: Python is a beginner-friendly programming
language used for web development, automation,
data science and AI.

You: exit
```

## 🧠 LangChain Concepts Covered

| Concept | Description |
|---|---|
| ChatOpenAI | Connects to OpenAI language models |
| ChatPromptTemplate | Creates reusable chat prompts |
| LCEL | Connects LangChain components using the pipe operator |
| invoke() | Executes the chain and returns the model response |
| dotenv | Loads API credentials from environment variables |

## 🔄 How It Works

1. User enters a question through the terminal.
2. LangChain receives the question.
3. ChatPromptTemplate formats the input.
4. The prompt is passed to the OpenAI model.
5. The model generates a response.
6. The chatbot displays the response.

## 🎯 Learning Objectives

This is my first hands-on project in my LangChain learning journey.

The main objective is to understand:
- How to connect an LLM using LangChain.
- How prompt templates work.
- How to build and execute a simple LCEL chain.
- How to manage API credentials securely.

## 🔮 Future Improvements

- Add conversation history.
- Implement streaming responses.
- Add custom system prompts.
- Support multiple LLM providers.
- Build a simple web interface.

## 👨‍💻 Author

**Your Name**

GitHub: [Your GitHub Profile](https://github.com/YOUR_USERNAME)

---

⭐ If you find this project useful, feel free to star the repository!

*Part of my 100 Days of AI learning journey.*