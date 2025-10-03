import getpass
import os
import dotenv

from langchain_core.prompts import ChatPromptTemplate
from langchain.chat_models import init_chat_model

dotenv.load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


def get_llm():
    if not os.environ.get("OPENAI_API_KEY"):
        os.environ["OPENAI_API_KEY"] = getpass.getpass("Enter API key for OpenAI: ")
    return init_chat_model("gpt-4o-mini", model_provider="openai")
