import pytest
from pydantic import ValidationError
from uuid import uuid4
from datetime import datetime

from app.schemas.calculation import CalculationCreate, CalculationResponse


def test_calculation_create_exponentiation_valid():
    calc = CalculationCreate(
        type="exponentiation",
        inputs=[2, 3],
        user_id=uuid4(),
    )

    assert calc.type == "exponentiation"
    assert calc.inputs == [2.0, 3.0]


def test_calculation_create_exponentiation_requires_exactly_two_inputs():
    with pytest.raises(ValidationError, match="Exponentiation requires exactly two numbers"):
        CalculationCreate(
            type="exponentiation",
            inputs=[2, 3, 4],
            user_id=uuid4(),
        )


def test_calculation_response_supports_exponentiation():
    calc = CalculationResponse(
        id=uuid4(),
        user_id=uuid4(),
        type="exponentiation",
        inputs=[2, 4],
        result=16,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )

    assert calc.type == "exponentiation"
    assert calc.result == 16
