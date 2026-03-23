from groq import Groq
from pydantic import BaseModel
import json

client = Groq(api_key="GROQ_API_KEY")


class KeyEntity(BaseModel):
    entity: str
    type: str


class EmailClassification(BaseModel):
    category: str
    priority: str
    confidence_score: float
    sentiment: str
    key_entities: list[KeyEntity]
    suggested_actions: list[str]
    requires_immediate_attention: bool
    estimated_response_time: str


response = client.chat.completions.create(
    model="moonshotai/kimi-k2-instruct-0905",
    messages=[
        {
            "role": "system",
            "content": "You are an email classification expert. Classify emails into structured categories with confidence scores, priority levels, and suggested actions.",
        },
        {
            "role": "user",
            "content": "Subject: URGENT: Server downtime affecting production\\n\\nHi Team,\\n\\nOur main production server went down at 2:30 PM EST. Customer-facing services are currently unavailable. We need immediate action to restore services. Please join the emergency call.\\n\\nBest regards,\\nDevOps Team",
        },
    ],
    response_format={
        "type": "json_schema",
        "json_schema": {
            "name": "email_classification",
            "schema": EmailClassification.model_json_schema(),
        },
    },
)

email_classification = EmailClassification.model_validate(
    json.loads(response.choices[0].message.content)
)
print(json.dumps(email_classification.model_dump(), indent=2))
