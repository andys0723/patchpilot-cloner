import pytest
from app.base import CamelModel


def test_camel_model_alias():
    class TestModel(CamelModel):
        first_name: str
        last_name: str

    model_instance = TestModel(first_name='John', last_name='Doe')

    assert model_instance.first_name == 'John'
    assert model_instance.last_name == 'Doe'
    assert model_instance.dict() == {'firstName': 'John', 'lastName': 'Doe'}