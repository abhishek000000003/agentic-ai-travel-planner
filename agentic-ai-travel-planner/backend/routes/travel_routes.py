from fastapi import APIRouter
from orchestrator.main_orchestrator import TravelOrchestrator

router = APIRouter()
orchestrator = TravelOrchestrator()

@router.post("/plan-trip")
def plan_trip(payload: dict):
    message = payload.get("message")
    result = orchestrator.execute(message)
    return result