# Project 01: Simple AI Chatbot 🤖

A simple AI-powered chatbot built using Python, LangChain and OpenAI.

This project demonstrates how to connect an OpenAI language model with LangChain and create an interactive chatbot using reusable prompt templates.

## 🚀 Features

- Interactive command-line chatbot.
- OpenAI GPT model integration.
- Reusable chat prompt templates.
- AI-generated responses.
- Environment variable management.

## 🛠️ Technologies Used

- Python
- LangChain
- LangChain OpenAI
- Python-dotenv
- OpenAI GPT-4.1-mini

## 📚 LangChain Concepts

**1. ChatOpenAI**

Connects the application to an OpenAI language model.

**2. ChatPromptTemplate**

Creates reusable prompts containing system and human messages.

**3. LCEL (LangChain Expression Language)**

Connects multiple LangChain components using the pipe operator.

**4. invoke()**

Executes the chain and returns the AI response.

## 📂 Project Structure

```text
01-simple-chatbot/
├── main.py
└── README.md
```

## ⚙️ Setup Instructions

### 1. Install dependencies

From the root project directory:

```bash
pip install -r requirements.txt
```

### 2. Configure API key

Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_openai_api_key
```

### 3. Run the application

```bash
python 01-simple-chatbot/main.py
```

## 💻 Example

```text
You: What is LangChain?

AI: LangChain is a framework for developing
applications powered by large language models.

You: What is Python?

AI: Python is a popular programming language
used for AI, automation and web development.

You: exit
```

## 🔄 Application Workflow

1. User enters a question.
2. ChatPromptTemplate formats the question.
3. ChatOpenAI processes the prompt.
4. The model generates a response.
5. The chatbot displays the answer.

## 🎯 Learning Outcome

Through this project, I learned how to:

- Connect an LLM using LangChain.
- Create reusable chat prompt templates.
- Build a simple LCEL chain.
- Execute chains using `invoke()`.
- Integrate OpenAI with Python.

---

**Part of my LangChain Learning Journey – Project 01.** 🚀