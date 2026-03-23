from groq import Groq
from pydantic import BaseModel
import json
import os
from dotenv import load_dotenv

load_dotenv()

test_client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

try:
    print("Attempting to contact Groq...")
    response = test_client.chat.completions.create(
        model="llama3-8b-8192", messages=[{"role": "user", "content": "Say hello!"}]
    )
    print("\n✅ SUCCESS! The key is alive. Groq says:")
    print(response.choices[0].message.content)

except Exception as e:
    print("\n🛑 FAILURE! The Groq server rejected the key.")
    print(e)


class ValidationStatus(BaseModel):
    is_valid: bool
    syntax_errors: list[str]


class SQLQueryGeneration(BaseModel):
    query: str
    query_type: str
    tables_used: list[str]
    estimated_complexity: str
    execution_notes: list[str]
    validation_status: ValidationStatus


response = test_client.chat.completions.create(
    model="moonshotai/kimi-k2-instruct-0905",
    messages=[
        {
            "role": "system",
            "content": "You are a SQL expert. Generate structured SQL queries from natural language descriptions with proper syntax validation and metadata.",
        },
        {
            "role": "user",
            "content": "Find all customers who made orders over $500 in the last 30 days, show their name, email, and total order amount",
        },
    ],
    response_format={
        "type": "json_schema",
        "json_schema": {
            "name": "sql_query_generation",
            "schema": SQLQueryGeneration.model_json_schema(),
        },
    },
)

sql_query_generation = SQLQueryGeneration.model_validate(
    json.loads(response.choices[0].message.content)
)
print(json.dumps(sql_query_generation.model_dump(), indent=2))
