from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os


load_dotenv()


model= ChatGoogleGenerativeAI(model="gemini-2.5-flash")

prompt="my name  is saurabh tell me about youself"

result=model.invoke(prompt)
print(result.content)