import pytest
from app.base import CamelModel

def test_camel_model():
    # Create an instance of the CamelModel with snake_case fields
    data = {
        "example_field": "value",
        "another_field": 123
    }
    model = CamelModel(**data)

    # Assert that the fields are correctly populated
    assert model.example_field == "value"
    assert model.another_field == 123

    # Check that the camelCase aliases are working
    assert model.dict(by_alias=True) == {
        "exampleField": "value",
        "anotherField": 123
    }