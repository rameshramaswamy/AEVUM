from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from src.mind.state.schema import AgentState

class ConsensusSynthesizer:
    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4o", temperature=0.1)

    async def synthesize(self, state: AgentState) -> dict:
        """
        Takes outputs from multiple agents and synthesizes them.
        Detects relationships (e.g., cortisol from poor sleep raising glucose).
        """
        messages = state["messages"]
        # Extract the last few messages from specialists
        specialist_responses = [m.content for m in messages if hasattr(m, 'name') and m.name in ["physiologist", "clinical_expert"]]
        
        prompt = f"""
        You are the AEVUM Chief Medical Integrator. 
        I have inputs from a Physiologist and a Clinical Expert regarding this user.
        
        Specialist Inputs:
        {chr(10).join(specialist_responses)}
        
        Your Task:
        1. Synthesize these into a unified, holistic health insight.
        2. Identify 'Cross-Domain' links (e.g., how sleep impacts metabolic markers).
        3. Ensure the final advice is consistent.
        """
        
        response = await self.llm.ainvoke([HumanMessage(content=prompt)])
        # We tag this as the 'final_synthesis'
        response.name = "synthesizer"
        return {"messages": [response]}