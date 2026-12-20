from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser

from backend.prompts import contextiq_prompt

load_dotenv()

llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        temperature=0.7
        )
 #build the lanchain pipeline
chain = contextiq_prompt | llm | StrOutputParser()

def get_response(question,language):
    response = chain.invoke({
        "question": question,
        "language": language
        })

    return response
