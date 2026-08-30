import asyncio
from google import genai
from app.core.config import get_settings

from google.genai import types as genai_types
from app.models.responses import SummaryResponse

async def test():
    settings = get_settings()
    client = genai.Client(api_key=settings.gemini_api_key)
    config = genai_types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=SummaryResponse,
    )
    try:
        response = await client.aio.models.generate_content(
            model=settings.gemini_model,
            contents="hello",
            config=config
        )
        print("Success:", response.text)
    except Exception as e:
        print("Error:", type(e).__name__, str(e))

if __name__ == "__main__":
    asyncio.run(test())
