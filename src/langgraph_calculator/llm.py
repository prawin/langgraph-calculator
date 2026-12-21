from langchain_google_genai import ChatGoogleGenerativeAI

def get_model() -> ChatGoogleGenerativeAI:
    """Get the Google GenAI model."""
    return ChatGoogleGenerativeAI(
      model="gemini-3.5-flash-lite",
      max_output_tokens=1024,
      timeout=120,
      max_retries=0,
      use_interactions_api=True,
      thinking_level="low",
    )
