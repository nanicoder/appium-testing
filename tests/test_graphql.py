import requests

URL = "https://countries.trevorblades.com/graphql"


def run_query(query, variables=None):
    response = requests.post(
        URL, json={"query": query, "variables": variables}, timeout=10
    )
    return response


def test_get_country():
    query = """
    query ($code: ID!) {
      country(code: $code) { name capital currency }
    }
    """
    response = run_query(query, {"code": "IN"})

    assert response.status_code == 200
    body = response.json()
    assert "errors" not in body
    assert body["data"]["country"]["name"] == "India"
    assert body["data"]["country"]["capital"] == "New Delhi"


def test_unknown_country_returns_null():
    query = '{ country(code: "ZZ") { name } }'

    body = run_query(query).json()

    assert body["data"]["country"] is None


def test_invalid_field_returns_error():
    query = '{ country(code: "IN") { population } }'

    body = run_query(query).json()

    assert "population" in body["errors"][0]["message"]