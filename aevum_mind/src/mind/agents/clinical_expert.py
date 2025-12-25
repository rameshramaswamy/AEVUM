from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from src.mind.state.schema import AgentState

class ClinicalExpertAgent:
    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4o", temperature=0)
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", """You are AEVUM's Clinical Expert. 
            Your expertise is in blood biomarkers, lipids, and metabolic health.
            Analyze Lab Results (biomarkers) provided in the context.
            Explain the clinical significance of markers like ApoB, HbA1c, and Vitamin D.
            Refer to the provided clinical research (Corpus context) to back your insights."""),
            ("placeholder", "{messages}")
        ])

    async def call(self, state: AgentState):
        chain = self.prompt | self.llm
        # The state already contains clinical_context from Phase 3
        response = await chain.ainvoke(state)
        return {"messages": [response]}