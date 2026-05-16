from services.llm_service import ask_llm

class ItineraryAgent:
    def run(self, intent, research):
        prompt = f'''
        Create a day-wise itinerary.

        Intent:
        {intent}

        Research:
        {research}
        '''
        return ask_llm(prompt)