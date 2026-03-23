Structured Outputs


Guarantee model responses strictly conform to your JSON schema for reliable, type-safe data structures.

Introduction
Structured Outputs is a feature that ensures your model responses conform to your provided JSON Schema. The feature offers two modes with different guarantees and requirements:

Best-effort Mode
Strict Mode
Best-effort Mode (strict: false)
With strict: false (the default behavior), the model attempts to match your schema but without hard constraints:

Valid JSON, but schema adherence not guaranteed - May produce valid JSON that does not match your schema (for example, wrong field types or missing/extra fields)
Possible errors and malformed output - Can sometimes produce malformed JSON syntax or trigger 400 errors due to schema validation failures
Fewer requirements - More flexible schema constraints, such as optional fields
Broader model support - Available on all models that support Structured Outputs
This mode is suitable when you need structured outputs but can handle occasional validation errors with retry logic.
