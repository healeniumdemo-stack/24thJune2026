import time


def test_status_24thjune2026(before_each_test):
    """GET /status and assert the service is UP.

    This test will retry several times (healing) if the endpoint is temporarily
    unavailable or returns an unexpected payload. It uses the `before_each_test`
    request fixture from `conftest.py`, which sets the `base_url`.
    """
    max_attempts = 5
    delay_seconds = 2

    for attempt in range(1, max_attempts + 1):
        response = before_each_test.get("/status")

        try:
            assert response.status == 200
            assert response.json() == {"status": "UP"}
            return
        except AssertionError:
            if attempt == max_attempts:
                # re-raise so pytest reports failure after final attempt
                raise
            time.sleep(delay_seconds)
