import asyncio
from aevum_mind.src.mind.state.persistence import MindStateStore
from aevum_mind.src.mind.tools.projections import StochasticProjectionTool
from langgraph.graph import StateGraph, END
from src.mind.state.schema import AgentState
from src.mind.agents.physiologist import PhysiologistAgent
from src.mind.orchestrator.router import MindRouter
from src.mind.core.guardrails import ClinicalGuardrail
from src.mind.orchestrator.consensus import ConsensusSynthesizer
from src.mind.core.prompt_factory import SystemPromptFactory
from src.mind.orchestrator.critic import MindCritic
from src.mind.agents.clinical_expert import ClinicalExpertAgent


class ProductionAevumMind:
    def __init__(self, redis_url: str):
        self.store = MindStateStore(redis_url)
        
        # Build the graph
        builder = StateGraph(AgentState)
        
        # Register Nodes
        builder.add_node("ingest", self._data_ingestion_node)
        builder.add_node("physiologist", PhysiologistAgent().execute)
        builder.add_node("clinical", ClinicalExpertAgent().execute)
        builder.add_node("synthesizer", self._synthesize_consensus)
        builder.add_node("safety", self._enforce_safety)

        # entry -> ingest -> [Parallel Specialists] -> synthesis -> safety
        builder.set_entry_point("ingest")
        builder.add_edge("ingest", "physiologist")
        builder.add_edge("ingest", "clinical")
        
        # Merge parallel paths into the synthesizer
        builder.add_edge("physiologist", "synthesizer")
        builder.add_edge("clinical", "synthesizer")
        
        builder.add_edge("synthesizer", "safety")
        builder.add_edge("safety", END)

        # Compile with Persistence Checkpointer
        self.app = builder.compile(checkpointer=self.store.get_checkpointer(),interrupt_before=["final_delivery"])


    async def _data_ingestion_node(self, state: AgentState):
        """Production: Parallel calls to Nexus (Phase 2) and Corpus (Phase 3)."""
        # Telemetry: Log start of reasoning
        return {"user_health_data": {"status": "fetched"}}
    
    async def _retrieve_and_personalize(self, state: AgentState):
        # Inject loop_count to track iterations
        return {"loop_count": state.get("loop_count", 0) + 1, "user_biography": "User dislikes intensive cardio."}

    async def _retrieve_and_personalize(self, state: AgentState):
        """
        Injects the user biography into the state from Redis/DB.
        """
        # Fetch from Memory module (Phase 4, Iteration 1)
        bio = "User is a 45yo male, focused on ApoB reduction, has chronic lower back pain."
        return {"user_biography": bio}

    async def _call_physiologist(self, state: AgentState):
        # Use PromptFactory to inject bio before calling LLM
        agent = PhysiologistAgent() # Assumed imported
        personalized_prompt = SystemPromptFactory.create_personalized_prompt(
            agent.base_prompt, state.get("user_biography", "")
        )
        # Call agent logic...
        return {"messages": [ ... ]}
        
    async def _retrieve_health_context(self, state: AgentState):
        """Bridge to Phase 2 (Nexus) and Phase 3 (Corpus)."""
        # Logic to call Aevum-Nexus and Aevum-Corpus APIs
        # state["user_health_data"] = await nexus_client.get_snapshot(...)
        return {"user_health_data": {"hrv": 65, "sleep_score": 82}}

    async def _verify_safety(self, state: AgentState):
        """Pass the final message through the Clinical Guardrail."""
        last_msg = state["messages"][-1].content
        check = ClinicalGuardrail.verify_response(last_msg)
        
        if not check["safe"]:
            return {"messages": [("assistant", "I cannot fulfill that request for safety reasons.")]}
        
        return {"messages": [("assistant", check["output"])]}
    

    async def _run_simulation(self, state: AgentState):
        """Node to handle 'What-if' projections."""
        tool = StochasticProjectionTool()
        # Logic to parse delta from message (e.g. '1 more hour')
        # In prod: use a small LLM call to extract parameters
        result = tool.simulate_sleep_impact(avg_sleep=7.0, avg_hrv=60, delta_hours=1.0)
        
        content = f"Simulating impact: Increasing sleep by 1h could raise HRV from {result.current} to {result.projected}. {result.insight}"
        return {"messages": [("assistant", content)]}
    
    async def _parallel_prefetch_node(self, state: AgentState):
        """
        Simultaneously fetches data from Nexus and Corpus while the 
        Supervisor analyzes the query intent.
        """
        # Use asyncio.gather to prevent serial blocking
        user_id = state["user_id"]
        query = state["messages"][-1].content
        
        # Run Nexus fetch and Corpus RAG in parallel
        nexus_task = self.nexus_client.get_health_snapshot(user_id)
        corpus_task = self.corpus_engine.get_context(query)
        
        health_data, clinical_context = await asyncio.gather(nexus_task, corpus_task)
        
        return {
            "user_health_data": health_data,
            "clinical_context": clinical_context
        }
    

class AdversarialNode:
    """
    Specifically designed to challenge the 'Consensus'. 
    It looks for overlooked drug-supplement interactions or contradictory 
    biomarker trends that the primary agents might have missed.
    """
    @staticmethod
    async def challenge(state: AgentState):
        draft_advice = state["messages"][-1].content
        # Logic: "Find 3 clinical reasons why this advice could be risky for the user."
        return {"critique": "The suggested high-protein intake may strain the user's trending-high Creatinine levels."}