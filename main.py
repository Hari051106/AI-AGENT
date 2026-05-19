from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_anthropic import ChatAnthropic
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_agent
from my_tools import search_tool, save_file


load_dotenv()
#prompt template
class ResponseSchema(BaseModel):
    topic: str = Field(description="The topic that was queried")
    summary: str = Field(description=
                         "A detailed summary of the topic , it must contain 300 words")
    source: list[str] = Field(description="List of sources used for the information")
    tools_used: list[str] = Field(description="List of tools used to gather the information")
#LLM

llm = ChatGroq(model="llama-3.1-8b-instant")

parser = PydanticOutputParser(pydantic_object=ResponseSchema)

query = input("What do you want to know about?:  ")

#agent
tools = [search_tool, save_file]
agent = create_agent(
    model=llm,
    system_prompt=f"""
    You are an AI assistant.

IMPORTANT RULES:

- Return ONLY valid JSON
- Do not explain anything
- Do not return markdown
- Do not return schema
- Do not return warnings
- Do not return notes
- Do not return plain text

The summary must be:
- detailed
- contain multiple sentences
- include examples and important facts

Follow the exact format instructions below:
{parser.get_format_instructions()}
""",
    
    tools=tools,
)

raw_response = agent.invoke({
                             
                             "messages":[
                                 {"role":"user", "content":query}
                             ]
                             
                             })
ai_op = str(raw_response["messages"][-1].content)

try:
    structured_response = parser.parse(ai_op)
    print(structured_response)
except Exception as e:
    print("Error" , e)