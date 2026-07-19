from openai import OpenAI


class ChatBot:

    def _init_(self, api_key):
        self.client = OpenAI(api_key=api_key)

        self.messages = [
            {
                "role": "system",
                "content": "You are a helpful AI assistant."
            }
        ]


    def get_response(self, user_input):

        self.messages.append({
            "role": "user",
            "content": user_input
        })


        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=self.messages
        )


        answer = response.choices[0].message.content

        self.messages.append({
            "role": "assistant",
            "content": answer
        })


        return answer