from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from pathlib import Path

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

# Create dynamic prompt template
prompt = ChatPromptTemplate.from_template("""
You are an expert professional blog writer.

Write a detailed and engaging blog article
based on the following details:

Topic: {topic}
Target Audience: {audience}
Writing Tone: {tone}
Word Count: {word_count}

Requirements:
1. Generate an attractive blog title.
2. Write an engaging introduction.
3. Use meaningful headings and subheadings.
4. Explain the topic clearly.
5. Include practical examples where relevant.
6. End with a strong conclusion.
7. Keep the language suitable for the target audience.

Generate the blog article now.
""")

parser = StrOutputParser()

chain = prompt | llm | parser

def generate_blog():
    topic = input("Enter blog topic: ")
    audience = input("Enter target audience: ")
    tone = input("Enter writing tone: ")
    word_count = input("Enter desired word count: ")

    print("\nGenerating your blog article...\n")

    response = chain.invoke({
        "topic": topic,
        "audience": audience,
        "tone": tone,
        "word_count": word_count
    })
    print("\n========== GENERATED BLOG ==========\n")
    print(response)
    output_path = Path(__file__).parent / "generated_blog.txt"
    with open(output_path, "w", encoding="utf-8") as file:
        file.write(response)

    print("\nBlog saved successfully!")



if __name__ == "__main__":
    generate_blog()