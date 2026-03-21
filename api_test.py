from google import genai
import pydantic
# make sure to add API key as env variable before run
client = genai.Client()

response = client.models.generate_content(
    model="gemini-3-flash-preview", contents="Explain how quantum computing" \
    " works in a few words"
)
print(response.text)
