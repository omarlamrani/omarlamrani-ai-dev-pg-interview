from google import genai
from pydantic import ValidationError
from schema import PromotionSchema
import json

INPUT_TEXT = """Ariel 3-in-1 Pods will be on promotion at Tesco and Asda from the first of
April through to the thirtieth, offering shoppers a twenty percent saving off the
standard shelf price. This promotion does not apply to convenience stores."""

INITIAL_PROMPT = f"""Extract the following fields from the text below and return ONLY valid JSON. 
Make sure to include the brand in the product_name.
Fields: product_name (string), brand (string), discount_percentage (integer),
promotion_start_date (YYYY-MM-DD), promotion_end_date (YYYY-MM-DD), eligible_retailers (list of strings).

Text: {INPUT_TEXT}"""

def clean_json_md(text):
    lines = response.text.strip().splitlines()

    if lines[0].startswith("```"):
        lines = lines[1:]
    if lines[-1].startswith("```"):
        lines = lines[:-1]

    cleaned = "\n".join(lines)
    return json.loads(cleaned)

# make sure to add API key as env variable before run
client = genai.Client()

response = client.models.generate_content(
    model="gemini-3-flash-preview", contents=INITIAL_PROMPT
)

try: 
    clean_json = clean_json_md(response.text)
    PromotionSchema(**clean_json)
    print("SUCCESS")
    print(clean_json)
except ValidationError as e:
    print("FAIL")
    print(e.errors())

