# Project 03: AI Blog Generator ✍️

An AI-powered blog generation application built using Python, LangChain and OpenAI.

This application generates structured blog articles based on user-provided topics, target audiences, writing tones and desired word counts.

## 🚀 Features

- Generate blog articles from any topic.
- Customize target audience.
- Select writing tone.
- Specify desired word count.
- Generate structured articles with headings and conclusions.
- Save generated articles as text files.

## 🛠️ Technologies Used

- Python
- LangChain
- LangChain OpenAI
- Python-dotenv
- OpenAI GPT-4.1-mini

## 📚 LangChain Concepts

| Concept | Description |
|---|---|
| ChatOpenAI | Connects to the OpenAI model |
| ChatPromptTemplate | Creates reusable dynamic prompts |
| Prompt Variables | Passes user inputs into prompts |
| StrOutputParser | Converts AI responses into plain text |
| LCEL | Connects prompt, model and parser |
| invoke() | Executes the generation chain |

## 📂 Project Structure

```text
03-ai-blog-generator/
├── main.py
├── README.md
└── generated_blog.txt
```

## ⚙️ Setup Instructions

### 1. Install dependencies

From the root repository directory:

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
python 03-ai-blog-generator/main.py
```

## 💻 Example Input

```text
Enter blog topic: Benefits of Artificial Intelligence

Enter target audience: Beginners

Enter writing tone: Professional

Enter desired word count: 500
```

## 📝 Example Output

The application generates a structured blog containing:

- An attractive title.
- An engaging introduction.
- Relevant headings and subheadings.
- Detailed explanations.
- Practical examples.
- A conclusion.

The generated article is saved as `generated_blog.txt`.

## 🔄 Application Workflow

1. User provides blog requirements.
2. ChatPromptTemplate creates a dynamic prompt.
3. ChatOpenAI generates the blog article.
4. StrOutputParser extracts the generated text.
5. The application displays and saves the article.

## 🎯 Learning Outcomes

Through this project, I learned how to:

- Create dynamic prompts using LangChain.
- Work with multiple prompt variables.
- Customize LLM output using prompt instructions.
- Build LCEL pipelines.
- Generate structured AI content.
- Save LLM-generated responses using Python.

---

**Part of my LangChain Learning Journey – Project 03.** 🚀

Learning by building, one project at a time!