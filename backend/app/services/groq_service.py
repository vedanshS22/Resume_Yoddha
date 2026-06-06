from langchain_groq import ChatGroq
from app.utils.config import GROQ_API_KEY

if GROQ_API_KEY is None:
    raise RuntimeError('GROQ_API_KEY is not set')

llm = ChatGroq(
    model='llama-3.3-70b-versatile',
    api_key=GROQ_API_KEY
)
