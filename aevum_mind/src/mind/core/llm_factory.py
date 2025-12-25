class LLMFactory:
    @staticmethod
    def get_model(task_type: str):
        if task_type == "routing":
            return ChatOpenAI(model="gpt-4o-mini")
        if task_type == "reasoning":
            return ChatAnthropic(model="claude-3-5-sonnet")
        return ChatOpenAI(model="gpt-4o")