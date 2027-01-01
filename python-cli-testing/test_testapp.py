import pytest

import testapp as app


@pytest.fixture(params=["nodict", "dict"])
def generate_initial_transform_parameters(request):
    test_input = {
        "name": "John Q. Public",
        "street": "123 Main St.",
        "city": "Anytown",
        "state": "FL",
        "zip": 99999,
    }
    expected_output = {
        "name": "John Q. Public",
        "street": "123 Main St.",
        "city": "Anytown",
        "state": "FL",
        "zip": 99999,
    }

    if request.param == "dict":
        test_input["relationships"] = {
            "siblings": ["Michael R. Public", "Suzy Q. Public"],
            "parents": ["John Q. Public Sr.", "Mary S. Public"],
        }
        expected_output["siblings"] = ["Michael R. Public", "Suzy Q. Public"]
        expected_output["parents"] = ["John Q. Public Sr.", "Mary S. Public"]

    return test_input, expected_output


def test_initial_transform(generate_initial_transform_parameters):
    test_input = generate_initial_transform_parameters[0]
    expected_output = generate_initial_transform_parameters[1]
    assert app.initial_transform(test_input) == expected_output
