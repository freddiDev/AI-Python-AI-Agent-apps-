# from langchain.chat_models import init_chat_model
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash")

with open("input.txt", "r") as f:
    input_text = f.read()

response = model.invoke(f"Where the best LLM model to build agentic AI Apps {input_text}")
print(response.content)