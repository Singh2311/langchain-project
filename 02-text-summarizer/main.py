#A simple Python application where you enter a long paragraph or article, 
# and AI converts it into a short, meaningful summary.

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

#Create prompt template
prompt = ChatPromptTemplate.from_template("""
You are an expert text summarizer.

Summarize the following text in simple English.
Keep the summary short and meaningful.

Text:
{text}

Summary:
""")

#create output parser
parser = StrOutputParser()

#build chain
chain = prompt | llm | parser

#get user input
text = input("Enter text to summarize:\n")

# Generate summary
summary = chain.invoke({"text":text})

print("\n Summary")
print(summary)




