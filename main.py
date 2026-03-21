from google import genai

INPUT_TEXT = """Ariel 3-in-1 Pods will be on promotion at Tesco and Asda from the first of
April through to the thirtieth, offering shoppers a twenty percent saving off the
standard shelf price. This promotion does not apply to convenience stores."""

INITIAL_PROMPT = f"""Extract the following fields from the text below and return ONLY valid JSON.
Fields: product_name (string), brand (string), discount_percentage (integer),
promotion_start_date (YYYY-MM-DD), promotion_end_date (YYYY-MM-DD), eligible_retailers (list of strings).

Text: {INPUT_TEXT}"""

# make sure to add API key as env variable before run
client = genai.Client()

response = client.models.generate_content(
    model="gemini-3-flash-preview", contents=INITIAL_PROMPT
)

print(response.text)


