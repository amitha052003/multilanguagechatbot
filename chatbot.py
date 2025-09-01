import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables from the .env file
load_dotenv()

# Get the API key from the environment variables
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file or environment variables.")

# Initialize the model with the key from the environment
llm = ChatGroq(
    temperature=0.2,
    groq_api_key=api_key,
    model_name="gemma-7b-it" # <-- CHANGE THIS LINE
)
response = llm.invoke("The first person who landed on the moon was...")
print(response.content)