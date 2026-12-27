
import os
from google import genai
from dotenv import load_dotenv
from prompts import SYSTEM_PROMPT

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


def generate_recipe(ingredients, cuisine, food_type):

    prompt = f"""
    {SYSTEM_PROMPT}

    Available ingredients: {ingredients}
    Preferred cuisine: {cuisine}
    Food preference: {food_type}

    Generate the best recipe using these ingredients.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
