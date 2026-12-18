import pytest


def pytest_addoption(parser):
    parser.addoption(
        "--run-llm",
        action="store_true",
        default=False,
        help="Run end-to-end tests that make real LLM API calls.",
    )


@pytest.fixture
def run_llm(request):
    return request.config.getoption("--run-llm")
