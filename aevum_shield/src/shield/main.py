from fastapi import FastAPI, Depends, Request
from src.shield.core.privacy import PIIGuard
from src.shield.core.audit import ClinicalAuditLogger

app = FastAPI()
audit_log = ClinicalAuditLogger(project_id="aevum-prod")

@app.middleware("http")
async def security_audit_middleware(request: Request, call_next):
    # Capture user identity from Keycloak token
    user_id = request.headers.get("X-User-ID", "anonymous")
    
    response = await call_next(request)
    
    # Async audit logging
    audit_log.log_event(user_id, request.method, request.url.path, str(response.status_code))
    return response

@app.post("/v1/reason")
async def secure_reasoning_endpoint(payload: dict):
    # 1. Scrub incoming user context for PII
    safe_payload = PIIGuard.scrub_context(payload)
    
    # 2. Proceed to Phase 2 (Reasoning) with safe data
    return {"message": "Data scrubbed and secure", "payload": safe_payload}