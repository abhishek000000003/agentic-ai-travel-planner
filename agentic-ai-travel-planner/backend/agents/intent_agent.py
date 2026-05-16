from services.llm_service import ask_llm

class IntentAgent:
    def run(self, user_input):
        prompt = f'''
        Extract destination, budget, days, and preferences.

        User Input:
        {user_input}

        Return structured response.
        '''
        return ask_llm(prompt)