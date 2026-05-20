# Notes: Pydantic

## 1) What is Pydantic?

Pydantic is a Python library for **runtime data validation, parsing, and serialization** using Python type hints.

It is **not an ORM**. Instead, it is a schema library built around `BaseModel` classes.

Pydantic helps you define data models, validate incoming values, transform data, and export structured output safely.

---

## 2) Why Pydantic?

Python type hints are useful for readability and static analysis, but they do not enforce runtime checks.

Pydantic fills that gap by:

- validating values at model creation
- parsing convertible types automatically
- raising errors for invalid input
- supporting complex nested data
- generating JSON-friendly output

---

## 3) Core Concepts

- `BaseModel`: the base class for Pydantic models.
- Fields are defined using Python annotations.
- Pydantic validates values when you instantiate a model.
- Convertible values are coerced when possible.
- Validation errors are raised when data cannot be converted.

---

## 4) Example 1: Simple Model

`1_simple_pydantic.py`

- Defines `Patient` with `name: str` and `age: int`.
- Instantiates the model using `Patient(**patient_info)`.
- Pydantic converts the string `'30'` into an integer.

Key points:

- `BaseModel` automatic parsing works for basic types.
- Data can be passed as a dictionary and unpacked with `**`.
- Models are easy to pass into functions like `insert_patient_data()` and `update_patient_data()`.

---

## 5) Example 2: Advanced Field Validation and Metadata

`2_advance_pydantic.py`

- Uses `Annotated` and `Field()` for richer schema metadata.
- Validates minimum and maximum length, numeric ranges, and strictness.
- Uses `EmailStr` for email validation.
- Supports `Optional` fields like `married` and `allergies`.

Important concepts:

- `Field(gt=0, lt=120)` enforces a valid age range.
- `Field(gt=0, strict=True)` forces `weight` to be a strict numeric type.
- `Annotated[...]` carries metadata like `title`, `description`, and `example`.

---

## 6) Example 3: Field Validators

`3_field_validator_pydantic.py`

- Shows `@field_validator` for individual fields.
- Validates `email` domain after regular validation.
- Transforms `name` into title case.

Example behavior:

- `email_validator` checks allowed domains: `['hdfc.com', 'sbi.com', 'icici.com']`.
- `name_transformer` returns `value.title()`.

Notes:

- `@field_validator(..., mode='after')` runs after standard validation.
- There is also `mode='before'` when you want to preprocess raw input.
- You can apply multiple validators to the same field.

---

## 7) Example 4: Model Validators

`4_model_validator_pydantic.py`

- Uses `@model_validator(mode='after')` for cross-field validation.
- Validates the whole model after all fields are parsed.
- Example rule: if `age > 60`, require `'emergency'` in `contact_details`.

Key idea:

- `model_validator` is ideal for inter-dependent fields.
- You can inspect multiple fields together and raise `ValueError`.

---

## 8) Example 5: Computed Fields

`5_computed_field_pydantic.py`

- Uses `@computed_field` on a property.
- Computes `bmi` from `weight` and `height`.
- The property is derived from model data, not stored directly.

Why use it:

- Computed fields let you expose derived attributes cleanly.
- They behave like normal model attributes when accessed.
- Useful for calculated values such as BMI, totals, or summaries.

---

## 9) Example 6: Nested Models

`6_nested_models_pydantic.py`

- Defines an `Address` model nested inside `Patient`.
- Demonstrates reusable structured data.
- Applies `@field_validator` on nested `Address` fields.

Benefits:

- Improves organization and readability.
- Enables validation for nested data structures.
- Lets models compose cleanly across related entities.

---

## 10) Example 7: Serialization

`7_serialization_pydantic.py`

- Shows how to serialize a model to JSON with `model_dump_json()`.
- `Patient` contains a nested `Address` model.
- Serialized output is a JSON string.

Notes:

- `model_dump_json()` returns JSON text.
- `model_dump()` returns native Python structures.
- You can use `include` and `exclude` to control which fields are dumped.

Example options:

- `model_dump(include=['name'])`
- `model_dump(exclude={'address': ['state']})`

---

## 11) Practical Notes

- Pydantic is especially useful for API request/response schemas, config parsing, and data ingestion.
- Use typed containers like `List[str]` and `Dict[str, str]` for structured fields.
- `EmailStr` is a built-in type for validating email addresses.
- `Optional[T]` allows missing or `None` values.
- Nested models allow hierarchical data organization.

---

## 12) Summary

- Pydantic validates data at runtime using type hints.
- It supports conversion, transformation, and error reporting.
- `field_validator` handles field-specific logic.
- `model_validator` handles cross-field rules.
- `computed_field` adds derived attributes.
- Nested models and serialization make it ideal for real-world applications.
