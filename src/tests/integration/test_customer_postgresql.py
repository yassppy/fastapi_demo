def test_create_customer_postgresql(client):

    response = client.post(
        "/customers",
        json={
            "name": "Miguel",
            "description": "Cliente integración PostgreSQL",
            "email": "miguel@test.com",
            "age": "25"
        }
    )


    assert response.status_code == 200


    data = response.json()


    assert data["name"] == "Miguel"
    assert data["email"] == "miguel@test.com"
    assert data["id"] is not None



def test_get_customer_not_found_postgresql(client):

    response = client.get(
        "/customers/99999"
    )


    assert response.status_code == 404


    assert response.json() == {
        "detail": "Customer not found"
    }
