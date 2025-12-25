import time
from google.cloud import bigquery

class ClinicalAuditLogger:
    """Logs every AI-reasoning step to BigQuery for clinical audit trails."""
    def __init__(self, project_id: str):
        self.client = bigquery.Client(project=project_id)
        self.table_id = f"{project_id}.aevum_audit.access_logs"

    def log_event(self, user_id: str, action: str, resource_type: str, status: str):
        rows_to_insert = [{
            "timestamp": time.time(),
            "user_id": user_id,
            "action": action,
            "resource": resource_type,
            "status": status
        }]
        # Background insert (don't block the main thread)
        self.client.insert_rows_json(self.table_id, rows_to_insert)