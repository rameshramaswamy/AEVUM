import logging
from typing import Type, TypeVar, Generic
from pydantic import BaseModel
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from src.mind.core.config import settings

T = TypeVar("T", bound=BaseModel)

class BaseAevumAgent(Generic[T]):
    def __init__(self, name: str, system_prompt: str, output_schema: Type[T]):
        self.name = name
        self.output_schema = output_schema
        # Production: Model tiering (routing on mini, reasoning on gpt-4o)
        self.llm = ChatOpenAI(model=settings.REASONING_MODEL, temperature=0).with_structured_output(output_schema)
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("placeholder", "{messages}")
        ])

    async def execute(self, state: dict) -> dict:
        """Executes the agent with telemetry and error handling."""
        try:
            chain = self.prompt | self.llm
            response = await chain.ainvoke(state)
            
            # Map structured output back to a message format for LangGraph
            return {
                "messages": [("assistant", f"[{self.name}]: {response.model_dump_json()}", {"name": self.name})],
                "last_agent": self.name
            }
        except Exception as e:
            logging.error(f"Agent {self.name} failed: {e}")
            raise e