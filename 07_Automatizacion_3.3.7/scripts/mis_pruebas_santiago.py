import httpx

API = "http://localhost:8000/api/v1"


def test_login_admin_exitoso():
    # Arrange + Act
    resp = httpx.post(
    f"{API}/auth/login",
    json={"email": "admin@sigep.com", "password": "admin123"},
    )
    # Assert
    assert resp.status_code == 200
    assert "access_token" in resp.json()


def test_operario_bloqueado_en_usuarios():
    # Arrange: login como operario
    login_op = httpx.post(
    f"{API}/auth/login",
    json={"email": "qa_op_demo@sigep.com", "password": "QaOperario123!"},
    )
    token = login_op.json()["access_token"]

    # Act: intentar listar usuarios
    resp = httpx.get(
    f"{API}/usuarios",
    headers={"Authorization": f"Bearer {token}"},
    )
    # Assert: debe bloquear con 403
    assert resp.status_code == 403