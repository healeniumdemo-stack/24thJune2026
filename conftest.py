import json
import pytest

filepath ="C:\\Playwright_python\\June2026_batch2_playwright_APITesting\\global_data.json"
# Read JSON file
with open(filepath, "r") as file:
    data = json.load(file)

@pytest.fixture(scope="function")
def before_each_test(playwright):

    request= playwright.request.new_context(
        base_url=data["base_url"]  # Pass only the URL string
    )

    yield request
    request.dispose()