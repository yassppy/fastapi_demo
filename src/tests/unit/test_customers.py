def test_create_customer(client):

    response = client.post(
        "/customers",
        json={
            "name": "Miguel",
            "description": "Test",
            "email": "test@test.com",
            "age": "25"
        }
    )

    assert response.status_code == 200

def test_customer_not_found(client):

    response = client.get("/customers/9999")

    assert response.status_code == 404

    assert response.json() == {
        "detail": "Customer not found"
    }
