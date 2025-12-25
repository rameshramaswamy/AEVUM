from typing import Any, Dict
from src.sentinel.guardrails.phi_scrubber import PHIScrubber
from google.cloud import bigquery

class SecureAnalyticsExporter:
    def __init__(self, project_id: str):
        self.client = bigquery.Client(project=project_id)
        self.table_id = f"{project_id}.aevum_analytics.clinical_logs"

    def export_reasoning_event(self, raw_event: Dict[str, Any]):
        """
        Final checkpoint: Scrub all PHI before data hits the public dataset.
        """
        # 1. De-identify
        scrubbed_data = PHIScrubber.scrub_dict(raw_event)
        
        # 2. Insert to BigQuery
        errors = self.client.insert_rows_json(self.table_id, [scrubbed_data])
        if errors:
            print(f"BQ Export Error: {errors}")