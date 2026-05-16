from services.llm_service import ask_llm

class BudgetAgent:
    def run(self, intent, itinerary):
        prompt = f'''
        Estimate total budget.

        Intent:
        {intent}

        Itinerary:
        {itinerary}
        '''
        return ask_llm(prompt)