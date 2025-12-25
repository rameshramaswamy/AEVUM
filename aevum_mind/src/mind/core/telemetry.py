import time
from langchain_community.callbacks.manager import get_openai_callback

class MindObservability:
    @staticmethod
    async def run_traced_query(graph, thread_id: str, query: str):
        """
        Executes a query while tracking cost (OpenAI) and latency.
        """
        with get_openai_callback() as cb:
            start_time = time.perf_counter()
            
            config = {"configurable": {"thread_id": thread_id}}
            result = await graph.ainvoke(
                {"messages": [("user", query)]}, 
                config=config
            )
            
            duration = time.perf_counter() - start_time
            
            # This data feeds Phase 5 Analytics
            telemetry_data = {
                "tokens": cb.total_tokens,
                "cost_usd": cb.total_cost,
                "latency_sec": duration,
                "thread_id": thread_id
            }
            return result, telemetry_data