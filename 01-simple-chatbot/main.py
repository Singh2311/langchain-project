from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

#connects to an LLM
llm = ChatOpenAI(model="gpt-6-luna")

#Creates reusable prompts
prompt = ChatPromptTemplate.from_messages({
    ("system", "You are a helpful AI assistant."),
    ("human", "{question}")
})

#connects components together with chain
chain = prompt | llm

while True:
    question = input("\nYou: ")
    if question.lower() == "exit":
        break
    #Executes the chain
    response = chain.invoke({"question":question })
    print("AI", response.content)


