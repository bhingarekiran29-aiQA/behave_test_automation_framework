from behave import given, when, then
from jsonschema import validate
import json
import allure


# ---------- CREATE ----------

@given("A user is created with POST requests")
def step_create_product(context):
    payload = {
        "title": "Automation Laptop",
        "price": 75000,
        "description": "API Automation Product",
        "image": "https://i.pravatar.cc",
        "category": "electronics"
    }

    context.response = context.api_client.post(
        endpoint="/products",
        body=payload
    )

    assert context.response.status_code == 200

    response_json = context.response.json()
    context.product_id = response_json["id"]

    # Field validation
    assert response_json["title"] == payload["title"]
    assert response_json["price"] == payload["price"]

    # Schema validation
    schema = json.load(open("schemas/product_schema.json"))
    validate(instance=response_json, schema=schema)

    allure.attach(
        context.response.text,
        name="POST Response",
        attachment_type=allure.attachment_type.JSON
    )


# ---------- PUT ----------

@when("That same user is updated with other details with PUT requests")
def step_update_product_put(context):
    payload = {
        "title": "Updated Automation Laptop",
        "price": 80000,
        "description": "Updated Description",
        "image": "https://i.pravatar.cc",
        "category": "electronics"
    }

    context.response = context.api_client.put(
        endpoint="/products/{id}",
        path_params={"id": context.product_id},
        body=payload
    )

    assert context.response.status_code == 200

    response_json = context.response.json()
    assert response_json["title"] == payload["title"]
    assert response_json["price"] == payload["price"]


# ---------- PATCH ----------

@when("One attribute from that same user is updated with PATCH request")
def step_update_product_patch(context):
    payload = {
        "price": 82000
    }

    context.response = context.api_client.patch(
        endpoint="/products/{id}",
        path_params={"id": context.product_id},
        body=payload
    )

    assert context.response.status_code == 200
    assert context.response.json()["price"] == payload["price"]


# ---------- GET ----------

@then("Verify the user is created with GET request")
def step_get_product(context):
    context.response = context.api_client.get(
        endpoint="/products/{id}",
        path_params={"id": context.product_id}
    )

    assert context.response.status_code == 200

    response_json = context.response.json()
    assert response_json["id"] == context.product_id

    # Schema validation
    schema = json.load(open("schemas/product_schema.json"))
    validate(instance=response_json, schema=schema)


# ---------- DELETE ----------

@when("Delete the same user with Delete request")
def step_delete_product(context):
    context.response = context.api_client.delete(
        endpoint="/products/{id}",
        path_params={"id": context.product_id}
    )

    assert context.response.status_code == 200


# ---------- VERIFY DELETE ----------

@then("Verify the user is deleted with GET request")
def step_verify_deleted(context):
    context.response = context.api_client.get(
        endpoint="/products/{id}",
        path_params={"id": context.product_id}
    )

    # FakeStore returns 404 after delete
    assert context.response.status_code == 404



# ---------- GET WITH ALL PARAMS ----------

@then("test")
def step_get_product(context):

    headers = {
        "Accept": "application/json",
        "Authorization": "Bearer dummy_token_123"
    }

    query_params = {
        "include": "details",
        "source": "automation"
    }

    auth = ("api_user", "api_password")  # Basic Auth example

    context.response = context.api_client.get(
        endpoint="/products/{id}",
        path_params={"id": context.product_id},
        headers=headers,
        query_params=query_params,
        auth=auth
    )

    assert context.response.status_code == 200

    response_json = context.response.json()
    assert response_json["id"] == context.product_id

    # Schema validation
    schema = json.load(open("schemas/product_schema.json"))
    validate(instance=response_json, schema=schema)

@then("API response time should be less than 3 seconds")
def step_validate_response_time(context):
    response_time = context.response.elapsed.total_seconds()
    assert response_time < 3, f"Response time {response_time} exceeded 3 seconds"