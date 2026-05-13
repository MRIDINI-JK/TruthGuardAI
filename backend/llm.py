import ollama

def generate_answer(question):

    response = ollama.chat(
        model='mistral',
        messages=[
            {
                'role': 'user',
                'content': question
            }
        ]
    )

    return response['message']['content']