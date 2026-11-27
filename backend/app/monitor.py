import requests
import time
from app.utils import logger

from app.config import DEFAULT_TIMEOUT, USER_AGENT

def check_website(url:str) -> dict:
    start_time = time.perf_counter()

    try:
        response = requests.get(
            url,
            timeout=DEFAULT_TIMEOUT,
            headers={"user-Agent":USER_AGENT}
        )

        response_time = round(
            (time.perf_counter() - start_time) * 1000, 2
        )

        status_code = response.status_code

        if 200 <= status_code < 400:
            status = "UP"
        elif 400 <= status_code < 500:
            status = "DEGRADED"
        else:
            status = "DOWN"

        logger.info(
            "Website: %s | Status: %s | HTTP: %s | Response: %s ms",
            url,
            status,
            status_code,
            response_time
        )

        return {
            "url": url,
            "status": status,
            "status_code": status_code,
            "response_time_ms": response_time,
            "error": None
        }

    except requests.exceptions.Timeout:
        logger.warning("Timeout while checking %s", url)
        return {
            "url": url,
            "status": "DOWN",
            "status_code": None,
            "response_time_ms": None,
            "error": "Request timed out",
        }

    except requests.exceptions.ConnectionError:
        logger.error("Connection failed for %s",url)
        return {
            "url": url,
            "status": "DOWN",
            "status_code": None,
            "response_time_ms": None,
            "error": "Connection failed"
        }

    except requests.exceptions.RequestException as e:
        logger.exception("Request error for %s", url)
        return {
            "url": url,
            "status": "ERROR",
            "status_code": None,
            "response_time_ms": None,
            "error": str(e)
        }

def check_multiple_websites(urls: list[str]) -> list[dict]:
    results = []

    for url in urls:
        result = check_website(url)
        results.append(result)

    return results
