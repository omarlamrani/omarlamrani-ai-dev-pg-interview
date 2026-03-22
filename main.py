from google import genai
from pydantic import ValidationError
from schema import PromotionSchema
import json

# good input text
INPUT_TEXT = """Ariel 3-in-1 Pods will be on promotion at Tesco and Asda from the first of
April through to the thirtieth, offering shoppers a twenty percent saving off the
standard shelf price. This promotion does not apply to convenience stores."""

# bad input text - should fail all 3 times
INPUT_TEXT = "Tide washing tablets will be on offer at Sainsbury's next month with money off the usual price."

INITIAL_PROMPT = f"""Extract the following fields from the text below and return ONLY valid JSON. 
Make sure to include the brand in the product_name. If the year is missing, assume it's 2026.
Fields: product_name (string), brand (string), discount_percentage (integer),
promotion_start_date (YYYY-MM-DD), promotion_end_date (YYYY-MM-DD), eligible_retailers (list of strings).

Text: {INPUT_TEXT}"""

def clean_json_md(text):
    lines = text.strip().splitlines()

    if lines[0].startswith("```"):
        lines = lines[1:]
    if lines[-1].startswith("```"):
        lines = lines[:-1]

    cleaned = "\n".join(lines)
    return json.loads(cleaned)

def run_extraction():
    # make sure to add API key as env variable before run
    client = genai.Client()
    last_output = None
    last_error = None
    prompt = INITIAL_PROMPT

    for attempt in range(1,4):
        print(f"\nAttempt {attempt}")
        response = client.models.generate_content(
            model="gemini-3-flash-preview", contents=prompt
        )
        raw = response.text

        try: 
            clean_json = clean_json_md(raw)
            PromotionSchema(**clean_json)
            print("SUCCESS")
            print(clean_json)
            return

        except ValidationError as e:
            last_output = raw
            last_error = str(e)
            print("FAIL")
            # print(last_error)
            prompt = f"""The previous attempt to extract fields from this text failed.
            
            Original text: {INPUT_TEXT}
            
            Your previous output was: {last_output}
            
            The error was: {last_error}
            
            Please fix the issues and try returning ONLY valid JSON with these fields, NO EXTRA TEXT just the JSON markdown 
            and don't invent data - if not available fill with null/None:
            product_name (string), brand (string), discount_percentage (integer),
            promotion_start_date (YYYY-MM-DD), promotion_end_date (YYYY-MM-DD), eligible_retailers (list of strings)."""

    print("3 attempts failed. Could not extract valid promotion data.")

if __name__ == "__main__":
    run_extraction()
