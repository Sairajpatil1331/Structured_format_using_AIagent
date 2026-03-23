from groq import Groq
from pydantic import BaseModel
import json
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))


class ValidationResult(BaseModel):
    is_valid: bool
    status_code: int
    error_count: int


class FieldValidation(BaseModel):
    field_name: str
    field_type: str
    is_valid: bool
    error_message: str
    expected_format: str


class ComplianceCheck(BaseModel):
    follows_rest_standards: bool
    has_proper_error_handling: bool
    includes_metadata: bool


class Metadata(BaseModel):
    timestamp: str
    request_id: str
    version: str


class StandardizedResponse(BaseModel):
    success: bool
    data: dict
    errors: list[str]
    metadata: Metadata


class APIResponseValidation(BaseModel):
    validation_result: ValidationResult
    field_validations: list[FieldValidation]
    data_quality_score: float
    suggested_fixes: list[str]
    compliance_check: ComplianceCheck
    standardized_response: StandardizedResponse


response = client.chat.completions.create(
    model="moonshotai/kimi-k2-instruct-0905",
    messages=[
        {
            "role": "system",
            "content": "You are an API response validation expert. Validate and structure API responses with error handling, status codes, and standardized data formats for reliable integration.",
        },
        {
            "role": "user",
            "content": 'Validate this API response: {"user_id": "12345", "email": "invalid-email", "created_at": "2024-01-15T10:30:00Z", "status": "active", "profile": {"name": "John Doe", "age": 25}}',
        },
    ],
    response_format={
        "type": "json_schema",
        "json_schema": {
            "name": "api_response_validation",
            "schema": APIResponseValidation.model_json_schema(),
        },
    },
)

api_response_validation = APIResponseValidation.model_validate(
    json.loads(response.choices[0].message.content)
)
print(json.dumps(api_response_validation.model_dump(), indent=2))
