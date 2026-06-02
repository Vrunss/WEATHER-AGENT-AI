from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os


load_dotenv()

user = ChatOpenAI(
        model="gpt-3.5-turbo",
        api_key=os.getenv("OPENAI_API_KEY")
    )

   
prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "you are a helpful assistant."),
            ( "user","give me the current weather of {city}" )
        ]
)
city = prompt | user 
response = city.invoke(
        {
            "city" : "Ahmedabad"
        }
)
print(response.content)
   