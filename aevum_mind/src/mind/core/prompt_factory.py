from typing import Optional

class SystemPromptFactory:
    """
    Injects the Long-Term Health Biography into specialized agent prompts.
    Ensures the AI doesn't suggest running to someone with 'chronic knee pain'.
    """
    
    @staticmethod
    def create_personalized_prompt(base_system_prompt: str, biography: str) -> str:
        biography_header = f"""
        ### USER HEALTH BIOGRAPHY (CONTEXT)
        {biography if biography else "New user, no historical context yet."}
        --------------------------------------------------
        """
        return biography_header + base_system_prompt