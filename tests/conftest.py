import pytest


def pytest_addoption(parser):
    parser.addoption("--recipe", default="minimal-lims", choices=["minimal-lims"])


@pytest.fixture
def recipe(request):
    return request.config.getoption("--recipe")
