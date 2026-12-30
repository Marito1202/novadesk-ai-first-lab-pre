
def test_health(client):
    result = client.get("/health")
    assert result.status_code == 200
    assert result.json()["status"] == "ok"


def test_create_list_get(client):
    payload = {"title": "Acceso al portal", "description": "No puedo iniciar sesión", "priority": "high"}
    created = client.post("/tickets", json=payload)
    assert created.status_code == 201
    ticket = created.json()
    assert ticket["status"] == "open"
    assert ticket["id"] == 1
    assert client.get("/tickets/1").json()["title"] == "Acceso al portal"
    assert len(client.get("/tickets").json()) == 1
    assert len(client.get("/tickets?status=resolved").json()) == 0


def test_transition_rules(client):
    ticket_id = client.post("/tickets", json={
        "title": "Falla en reporte", "description": "No actualiza tabla", "priority": "medium"
    }).json()["id"]
    direct_resolution = client.patch(f"/tickets/{ticket_id}/status", json={"status": "resolved"})
    assert direct_resolution.status_code == 409
    assert client.patch(f"/tickets/{ticket_id}/status", json={"status": "in_progress"}).status_code == 200
    assert client.patch(f"/tickets/{ticket_id}/status", json={"status": "resolved"}).status_code == 200
    assert client.patch(f"/tickets/{ticket_id}/status", json={"status": "open"}).status_code == 409


def test_missing_ticket(client):
    assert client.get("/tickets/9999").status_code == 404


def test_input_validation(client):
    resp = client.post("/tickets", json={
        "title": "X", "description": "short", "priority": "urgent"
    })
    assert resp.status_code == 422
