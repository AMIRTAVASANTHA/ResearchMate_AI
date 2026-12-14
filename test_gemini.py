
from utils.config import client, MODEL_NAME

response = client.models.generate_content(
    model=MODEL_NAME,
    contents="Reply with: ResearchMate Gemini connection successful!"
)

print(response.text)
