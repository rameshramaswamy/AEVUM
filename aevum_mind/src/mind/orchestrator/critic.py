from typing import Literal
from src.mind.state.schema import AgentState

class MindCritic:
    """
    Evaluates the synthesis for completeness and safety.
    If the answer ignores past user feedback or has gaps, it triggers a loop-back.
    """
    
    @staticmethod
    def evaluate_completeness(state: AgentState) -> Literal["refine", "approve"]:
        # Max loops to prevent infinite LLM recursion
        if state.get("loop_count", 0) >= 2:
            return "approve"

        last_message = state["messages"][-1].content.lower()
        biography = state.get("user_biography", "").lower()
        
        # Logic: Did the agent suggest something the user previously hated?
        # Example: User bio says "Hates cold showers", Agent suggests "Cold Plunge"
        if "cold" in biography and "cold" in last_message:
            return "refine"
            
        # Logic: Is the answer too generic?
        if len(last_message.split()) < 20:
            return "refine"
            
        return "approve"