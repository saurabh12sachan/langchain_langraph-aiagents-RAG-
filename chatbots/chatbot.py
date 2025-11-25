from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import  SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()
model=ChatGoogleGenerativeAI(model="gemini-2.5-flash")


# Chat history MUST be a list
chat_history=[SystemMessage(content="you are ahelpful assistant")]
while True:
    user_input=input("You:")

      # Add user message to history
    chat_history.append(HumanMessage(content=user_input))
    if user_input.lower()=="exit":
        break

     # Invoke model with chat history
    result=model.invoke(chat_history)

    
    
    # Add AI response to history

    chat_history.append(AIMessage(content=result.content))
    print("Bot:", result.content)


print("chat_history:", chat_history)



