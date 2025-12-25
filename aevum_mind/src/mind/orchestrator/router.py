from typing import Literal
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from src.mind.state.schema import AgentState

class MindSupervisor:
    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    async def route(self, state: AgentState) -> Literal["physiologist", "clinical_expert", "simulator"]:
        """
        Routes based on semantic intent and available data.
        """
        last_message = state["messages"][-1].content
        
        prompt = f"""
        Given the user query, which specialist should handle it?
        1. 'physiologist' for sleep, HRV, exercise, fatigue.
        2. 'clinical_expert' for blood tests, biomarkers, ApoB, glucose.
        3. 'simulator' for "What if" questions or projections.
        
        Query: {last_message}
        Response: (one word only)
        """
        
        response = await self.llm.ainvoke([HumanMessage(content=prompt)])
        decision = response.content.strip().lower()
        
        return decision if decision in ["physiologist", "clinical_expert", "simulator"] else "physiologist"