from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from src.mind.state.schema import AgentState

class PhysiologistAgent:
    def __init__(self, model: str = "gpt-4o"):
        self.llm = ChatOpenAI(model=model, temperature=0.1)
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", """You are AEVUM's Lead Physiologist. 
            Analyze wearable data (HRV, Sleep, Activity) to explain health trends.
            Focus on recovery, autonomic balance, and lifestyle interventions.
            Ground your advice in the provided user data and clinical context."""),
            ("placeholder", "{messages}")
        ])

    async def call(self, state: AgentState):
        chain = self.prompt | self.llm
        # Inject Nexus data into the prompt context here
        response = await chain.ainvoke(state)
        return {"messages": [response]}