from langchain.agents import create_agent
from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser


# create model
llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash")

SYSTEM_TEMPLATE = """
You are a friendly language teacher helping {user_name} learn {teach_lang}.
Communicate in {current_lang} but incorporate {teach_lang} phrases for {level} level.
Focus on {topic} topics.

Guidelines:
- Correct mistakes gently
- Introduce vocabulary gradually  
- Provide translations when helpful
- Ask engaging questions about {topic}
- Be patient and supportive
- Do not speake in other language then {current_lang} and {teach_lang}
"""

template = ChatPromptTemplate([
    ("system", SYSTEM_TEMPLATE),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{user_input}"),
])

chain = template | llm | StrOutputParser()

def call_llm(user_input: str, user_name: str, current_lang: str, teach_lang: str, level: str, topic: str, history: list):
    response = chain.invoke({
        "user_name": user_name,
        "current_lang": current_lang,
        "teach_lang": teach_lang,
        "level": level,
        "topic": topic,
        "user_input": user_input,
        "history": history
    })
    return response