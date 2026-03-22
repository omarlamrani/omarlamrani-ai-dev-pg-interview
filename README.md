# omarlamrani-ai-dev-pg-interview

## Task
Use an LLM (Google Gemini in our case) to extract structured
promotion data from normal text, validates the output against
a strict schema, and retries intelligently if validation fails.

## Code Logic
1. Send an input promotional text to Google Gemini with a structured prompt requesting output in a JSON format
2. Parse and validate the JSON response against the given schema
3. If validation fails, retries up to 3 times asking it to self-correct
4. Print the validated JSON on success **OR** a clear error message aftern all retries are exhausted

## Tech Stack Used:
- Python 3.14
- Google Gemini API - free tier `gemini-3-flash-preview`
- Pydantic

## Setup

### 1. Clone the repo
```
git clone https://github.com/omarlamrani/omarlamrani-ai-dev-pg-interview.git
cd omarlamrani-ai-dev-pg-interview
```

### 2. Install dependencies
```
pip install -r requirements.txt
```
### 3. Set your Gemini API key
Make sure to define your API key as an env variable in you terminal, the gemini package doesn't operate with global vars in the script
```
export GEMINI_API_KEY=your_api_key_here
```

### 4. Run the script
*just placeholder for now*
```
python main.py
```
## Example Output
```
{
  "product_name": "Ariel 3-in-1 Pods",
  "brand": "Ariel",
  "discount_percentage": 20,
  "promotion_start_date": "2026-04-01",
  "promotion_end_date": "2026-04-30",
  "eligible_retailers": ["Tesco", "Asda"]
}
```
## Schema for validation

We will be validating our outputs based on the following schema - checking variable names, data types, format and size of output

| VariableName           | DataType           |
|------------------------|----------------|
| product_name           | string         |
| brand                  | string         |
| discount_percentage    | integer        |
| promotion_start_date   | date (YYYY-MM-DD) |
| promotion_end_date     | date (YYYY-MM-DD) |
| eligible_retailers     | list of strings |

## Approach

### Prompt Design
The initial prompt instructs our LLM to return only valid JSON with no additional text or markdown.

*UPDATE:* Our prompt did end up returning correct JSON but with extra (```json...``) markdowns. I felt it was safer to parse than to ask LLM to remove.

### Validation
Pydantic for validation as it was recommended in the task description, we will be exploring how to use it effeciently with the retry logic; this way the LLM knows exactly what went wrong and what to fix.

*UPDATE:* We ended up setting a BaseModel class based on our promotion schema given in the task - for incomplete texts it would fail, but I believe there might be a way to setup some of the json parts as optional 

### Retry Logic
Each retry prompt includes three things:
- The original input text (so the LLM retains full context)
- Its previous output (so it can see what it produced)
- The specific validation error (so it knows precisely what to correct)

This way we are implementing a self-feedback loop rather than a blind retry

*Notice:* We had to slightly alter the feedback text, as some of the lighter LLM's would forget to only send JSON and instead explain that they couldn't find full information - which is not what we want.

## Assumptions
- The promotion year is 2026 (not stated in the input text, but inferred
  from current date context)
- Brand and product_name are treated as distinct fields: brand is the manufacturer label ("Ariel"), product_name is the full product("Ariel 3-in-1 Pods")

## Potential Improvments
- **Batch inputs:** Extend the script to accept a list of promotional texts (eg. CSV file)
- **Configurable schema:** Allow the target schema to be defined in a file to make the script reusable for any extraction task
- **Correct Logging:** Replace print statements with proper logging levels (INFO, WARNING, ERROR)
- **Confidence rate:** Determine confidence/accuracy rate of LLM

