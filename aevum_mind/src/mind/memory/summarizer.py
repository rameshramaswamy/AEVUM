from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

class MemorySummarizer:
    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
        self.prompt = ChatPromptTemplate.from_template("""
        Update the user's Long-term Health Biography based on the current interaction.
        Extract: 
        1. New health goals.
        2. Persistent complaints (e.g., knee pain, poor sleep).
        3. Preferences (e.g., 'doesn't like keto').
        
        Current Bio: {current_bio}
        New Interaction: {chat_history}
        
        Return a concise, updated Bio-Profile.
        """)

    async def update_profile(self, current_bio: str, history: str) -> str:
        chain = self.prompt | self.llm
        response = await chain.ainvoke({
            "current_bio": current_bio,
            "chat_history": history
        })
        return response.content