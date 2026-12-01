import os

from dotenv import load_dotenv
from openai import OpenAI

# from lab03.scope import Scope

load_dotenv()


api_key = os.environ["LLM_API_KEY"]
base_url = os.environ["LLM_BASE_URL"]
model_name = os.environ["LLM_MODEL"]

print("Ключ найден:", bool(api_key))
print("Модель:", model_name)

# хранение секретов вне кода чтобы ключ не попал в git или его не урали
# модель / ссылка сервер

client = OpenAI(
    api_key=api_key,
    base_url=base_url,
)

instructions = "Отвечай кратко и понятно на русском языке."
user_input = "Объясни первокурснику, что такое API."
response = client.responses.create(
    model=model_name,
    instructions=instructions,
    input=user_input,
)

answer = response.output_text

print(answer)

answer = response.output_text
print(answer)

# if __name__ == "__main__":
#     scope = Scope()
    
#     print(scope.api_key)
