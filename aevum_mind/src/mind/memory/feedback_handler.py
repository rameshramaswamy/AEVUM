from src.mind.memory.manager import MindMemory

class UserFeedbackHandler:
    def __init__(self, memory: MindMemory):
        self.memory = memory

    async def register_failed_intervention(self, user_id: str, intervention: str, reason: str):
        """
        Codifies 'What didn't work' into the permanent biography.
        """
        current_bio = await self.memory.load_biography(user_id)
        
        entry = f"\n[USER_FEEDBACK_REJECTION]: User rejected '{intervention}'. Reason: {reason}."
        updated_bio = current_bio + entry
        
        # Persist updated bio to Phase 2 (Nexus) via Memory Manager
        await self.memory.save_biography(user_id, updated_bio)
        print(f"AEVUM learned from user: {reason}")