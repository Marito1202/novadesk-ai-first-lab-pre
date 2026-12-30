import pytest


def create_sample(client):
    response = client.post("/tickets", json={
        "title": "Falla de acceso",
        "description": "El sistema no permite ingresar",
        "priority": "medium"
    })
    assert response.status_code == 201
    return response.json()["id"]


def test_assign_ticket(client):
    ticket_id = create_sample(client)

    response = client.patch(
        f"/tickets/{ticket_id}/assignee",
        json={"assigned_to": "  Andrea  "}
    )

    assert response.status_code == 200
    assert response.json()["assigned_to"] == "Andrea"
    assert response.json()["status"] == "open"

    saved = client.get(f"/tickets/{ticket_id}")
    assert saved.json()["assigned_to"] == "Andrea"


@pytest.mark.parametrize("invalid", ["", "   "])
def test_reject_blank_assignee(client, invalid):
    ticket_id = create_sample(client)

    response = client.patch(
        f"/tickets/{ticket_id}/assignee",
        json={"assigned_to": invalid}
    )

    assert response.status_code == 422

    saved = client.get(f"/tickets/{ticket_id}")
    assert saved.json()["assigned_to"] is None


def test_assign_missing_ticket(client):
    response = client.patch(
        "/tickets/9999/assignee",
        json={"assigned_to": "Andrea"}
    )

    assert response.status_code == 404