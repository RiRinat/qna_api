def test_create_question(client):
    response = client.post(
        "/questions/",
        json={"text": "Test question?"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["text"] == "Test question?"
    assert "id" in data


def test_get_questions(client):
    client.post("/questions/", json={"text": "Test question?"})

    response = client.get("/questions/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    assert data[0]["text"] == "Test question?"


def test_get_question_not_found(client):
    response = client.get("/questions/999")
    assert response.status_code == 404
