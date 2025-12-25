class ContextPruner:
    """
    Prevents Context Saturation by summarizing older turns 
    into 'Episodic Memories' while keeping latest turns as 'Working Memory'.
    """
    @staticmethod
    def prune(messages: list, max_tokens: int = 4000):
        # Keeps the system prompt and last 3 turns, 
        # compresses everything in between.
        pass