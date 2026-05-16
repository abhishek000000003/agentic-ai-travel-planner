from services.llm_service import ask_llm

class ResearchAgent:
    def run(self, intent):
        prompt = f'''
        Research destination details.

        Data:
        {intent}

        Include:
        - attractions
        - weather
        - food
        - travel tips
        '''
        return ask_llm(prompt)