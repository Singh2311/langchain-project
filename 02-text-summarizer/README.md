# Project 02: AI Text Summarizer 📝

An AI-powered text summarization application built using Python, LangChain and OpenAI.

This application takes long paragraphs or articles as input and generates short, meaningful summaries using a Large Language Model (LLM).

## 🚀 Features

- Accepts long text as input.
- Generates concise AI summaries.
- Reusable prompt templates.
- Plain-text output using StrOutputParser.
- Simple command-line interface.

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

Creates reusable prompts with dynamic text variables.

**3. StrOutputParser**

Converts the model's AI message response into a plain Python string.

**4. LCEL (LangChain Expression Language)**

Connects the prompt, model and output parser into one execution pipeline.

**5. invoke()**

Executes the summarization chain with the supplied text.

## 📂 Project Structure

```text
02-text-summarizer/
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
python 02-text-summarizer/main.py
```

## 💻 Example

**Input:**

```text
Artificial Intelligence is a technology that
enables machines to perform tasks that normally
require human intelligence. It includes machine
learning, deep learning and natural language
processing. AI is widely used in healthcare,
banking, education and software development.
```

**Output:**

```text
AI enables machines to perform human-like tasks
and is widely used in industries such as
healthcare, banking and education.
```

## 🔄 Application Workflow

1. User enters a long paragraph or article.
2. ChatPromptTemplate creates the summarization prompt.
3. ChatOpenAI generates the summary.
4. StrOutputParser extracts the plain-text response.
5. The summarized text is displayed.

## 🎯 Learning Outcome

Through this project, I learned how to:

- Create dynamic prompt templates.
- Use LangChain output parsers.
- Build multi-component LCEL chains.
- Control LLM responses through prompt instructions.
- Process AI model responses as plain strings.

---

**Part of my LangChain Learning Journey – Project 02.** 🚀