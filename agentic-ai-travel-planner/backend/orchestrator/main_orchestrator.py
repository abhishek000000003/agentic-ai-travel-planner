from agents.intent_agent import IntentAgent
from agents.research_agent import ResearchAgent
from agents.itinerary_agent import ItineraryAgent
from agents.budget_agent import BudgetAgent

class TravelOrchestrator:
    def __init__(self):
        self.intent_agent = IntentAgent()
        self.research_agent = ResearchAgent()
        self.itinerary_agent = ItineraryAgent()
        self.budget_agent = BudgetAgent()

    def execute(self, user_input):
        intent = self.intent_agent.run(user_input)
        research = self.research_agent.run(intent)
        itinerary = self.itinerary_agent.run(intent, research)
        budget = self.budget_agent.run(intent, itinerary)

        return {
            "intent": intent,
            "research": research,
            "itinerary": itinerary,
            "budget": budget
        }