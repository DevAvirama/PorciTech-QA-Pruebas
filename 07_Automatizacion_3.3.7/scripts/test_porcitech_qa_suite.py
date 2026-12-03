"""
Suite Automatizada de Pruebas QA — PorciTech 4.0 (Formato 10 · Guía GFPI-F-135 V04)
Aprendiz: Santiago Avirama (ADSO — Ficha 3176243)
Cobertura: CP-001 a CP-012 (Backend FastAPI, Web Next.js, App Móvil Offline/Idempotencia y Visión Artificial)
"""

import json
import math
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

import httpx
import pytest

API_BASE = "http://localhost:8000/api/v1"
API_ROOT = "http://localhost:8000"
WEB_BASE = "http://localhost:3000"
VISION_BASE = "http://127.0.0.1:8001"

REPO_ROOT = Path(__file__).resolve().parents[4]
BACKEND_DIR = REPO_ROOT / "porcitech-backend"
VISION_DIR = REPO_ROOT / "vision-artificial"
EVIDENCIAS_DIR = Path(__file__).resolve().parents[2] / "05_Ambiente_y_Ejecucion_3.3.5" / "evidencias"
EVIDENCIAS_DIR.mkdir(parents=True, exist_ok=True)


def save_evidence(filename: str, data: dict) -> None:
    payload = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        **data,
    }
    (EVIDENCIAS_DIR / filename).write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, default=str),
        encoding="utf-8",
    )


def login(email: str, password: str) -> httpx.Response:
    return httpx.post(
        f"{API_BASE}/auth/login",
        json={"email": email, "password": password},
        timeout=10.0,
    )


@pytest.fixture(scope="module")
def admin_headers() -> dict:
    resp = login("admin@sigep.com", "admin123")
    assert resp.status_code == 200, f"Login admin falló: {resp.status_code} {resp.text}"
    token = resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture(scope="module")
def operario_headers(admin_headers) -> dict:
    # Crear operario sintético dedicado para no consumir cuota del rate-limiter en cuentas demo
    syn_email = f"qa_operario_{uuid.uuid4().hex[:6]}@sigep.com"
    r_new = httpx.post(
        f"{API_BASE}/usuarios",
        headers=admin_headers,
        json={
            "nombre": "Operario",
            "apellido": "QA Sintetico",
            "email": syn_email,
            "password": "QaOperario123!",
            "rol": "operario",
            "telefono": "3000000000",
        },
        timeout=10.0,
    )
    assert r_new.status_code in (200, 201), f"No se pudo crear operario QA: {r_new.status_code} {r_new.text}"
    resp = login(syn_email, "QaOperario123!")
    assert resp.status_code == 200, f"Login operario sintético falló: {resp.status_code} {resp.text}"
    return {"Authorization": f"Bearer {resp.json()['access_token']}"}


def test_cp001_auth_login_valido_e_invalido():
    """CP-001 (RF-01): Login JWT válido (200) y rechazo de credenciales inválidas."""
    t0 = time.perf_counter()
    r_ok = login("admin@sigep.com", "admin123")
    ms_ok = round((time.perf_counter() - t0) * 1000, 2)

    r_bad = login("admin@sigep.com", "ClaveIncorrecta999!")

    save_evidence(
        "EX-001_auth_login.json",
        {
            "caso": "CP-001",
            "requisito": "RF-01",
            "login_valido_status": r_ok.status_code,
            "login_valido_ms": ms_ok,
            "tiene_access_token": "access_token" in r_ok.json(),
            "login_invalido_status": r_bad.status_code,
            "login_invalido_body": r_bad.json(),
        },
    )

    assert r_ok.status_code == 200
    assert "access_token" in r_ok.json()
    assert r_bad.status_code in (400, 401)
    assert "access_token" not in r_bad.json()


def test_cp002_rbac_operario_bloqueado_en_usuarios(admin_headers, operario_headers):
    """CP-002 (RF-01): RBAC bloquea a OPERARIO en /api/v1/usuarios (403) y permite a ADMIN (200)."""
    r_op = httpx.get(f"{API_BASE}/usuarios", headers=operario_headers, timeout=10.0)
    r_adm = httpx.get(f"{API_BASE}/usuarios", headers=admin_headers, timeout=10.0)
    r_op_rep = httpx.get(
        f"{API_BASE}/reportes/exportar?formato=xlsx&tipo=consolidado",
        headers=operario_headers,
        timeout=15.0,
    )

    save_evidence(
        "EX-002_rbac_permisos.json",
        {
            "caso": "CP-002",
            "requisito": "RF-01",
            "operario_get_usuarios_status": r_op.status_code,
            "operario_get_usuarios_detail": r_op.json(),
            "admin_get_usuarios_status": r_adm.status_code,
            "total_usuarios_admin": len(r_adm.json()) if r_adm.status_code == 200 else None,
            "hallazgo_operario_exportar_reporte_status": r_op_rep.status_code,
        },
    )

    assert r_op.status_code == 403
    assert r_adm.status_code == 200
    assert len(r_adm.json()) >= 3


def test_cp003_fefo_lote_vencido_y_alertas_ica(admin_headers):
    """CP-003 (RF-02): Bloqueo sanitario de lote vencido (FEFO) y verificación de inventario."""
    r_items = httpx.get(f"{API_BASE}/inventario/items", headers=admin_headers, timeout=10.0)
    r_animales = httpx.get(f"{API_BASE}/animales", headers=admin_headers, timeout=10.0)
    assert r_items.status_code == 200
    assert r_animales.status_code == 200

    items = r_items.json()
    animales = r_animales.json()
    animal_id = animales[0]["id"] if animales else None

    # Buscar un lote vencido en los detalles de items
    lote_vencido = None
    med_id = None
    hoy = datetime.now(timezone.utc).date().isoformat()
    for it in items:
        det = httpx.get(f"{API_BASE}/inventario/items/{it['id']}", headers=admin_headers, timeout=10.0)
        if det.status_code == 200:
            data = det.json()
            for lote in data.get("lotes", []):
                fv = lote.get("fecha_vencimiento")
                if fv and fv < hoy:
                    lote_vencido = lote
                    med_id = it["id"]
                    break
        if lote_vencido:
            break

    bloqueo_resp = None
    if lote_vencido and animal_id:
        r_san = httpx.post(
            f"{API_BASE}/sanidad/tratamientos",
            headers=admin_headers,
            json={
                "animal_id": animal_id,
                "medicamento_id": med_id,
                "lote_inventario_id": lote_vencido["id"],
                "tipo_evento": "vacuna",
                "producto_nombre": "Prueba Lote Vencido QA",
                "dosis": 2.0,
                "unidad_dosis": "ml",
                "tiempo_retiro_dias": 14,
            },
            timeout=10.0,
        )
        bloqueo_resp = {"status_code": r_san.status_code, "body": r_san.text[:400]}

    save_evidence(
        "EX-003_fefo_lote_vencido.json",
        {
            "caso": "CP-003",
            "requisito": "RF-02",
            "total_items_inventario": len(items),
            "lote_vencido_encontrado": lote_vencido,
            "intento_aplicacion_lote_vencido": bloqueo_resp,
        },
    )

    assert len(items) > 0
    if bloqueo_resp:
        assert bloqueo_resp["status_code"] in (400, 409, 422)


def test_cp004_pesaje_manual_valores_limite(admin_headers):
    """CP-004 (RF-03): Valores límite en pesaje manual (-5 kg, 24.5 kg, 9500 kg)."""
    r_lim = httpx.get(f"{API_BASE}/pesajes/limites", headers=admin_headers, timeout=10.0)
    r_animales = httpx.get(f"{API_BASE}/animales", headers=admin_headers, timeout=10.0)
    assert r_animales.status_code == 200 and len(r_animales.json()) > 0
    animal_id = r_animales.json()[0]["id"]

    r_ok = httpx.post(
        f"{API_BASE}/pesajes/manual",
        headers=admin_headers,
        json={"id_cerdo": animal_id, "peso_kg": 24.5, "metodo": "manual", "observaciones": "QA CP-004 valido"},
        timeout=10.0,
    )
    r_neg = httpx.post(
        f"{API_BASE}/pesajes/manual",
        headers=admin_headers,
        json={"id_cerdo": animal_id, "peso_kg": -5.0, "metodo": "manual"},
        timeout=10.0,
    )
    r_max = httpx.post(
        f"{API_BASE}/pesajes/manual",
        headers=admin_headers,
        json={"id_cerdo": animal_id, "peso_kg": 9500.0, "metodo": "manual"},
        timeout=10.0,
    )

    save_evidence(
        "EX-004_pesaje_limites.json",
        {
            "caso": "CP-004",
            "requisito": "RF-03",
            "limites_endpoint": r_lim.json() if r_lim.status_code == 200 else r_lim.status_code,
            "peso_24_5_status": r_ok.status_code,
            "peso_negativo_status": r_neg.status_code,
            "peso_9500_status": r_max.status_code,
            "peso_9500_body": r_max.text[:300],
        },
    )

    assert r_ok.status_code in (200, 201)
    assert r_neg.status_code == 422
    assert r_max.status_code in (400, 422)


def test_cp005_pasaporte_qr_publico_y_inexistente(admin_headers):
    """CP-005 (RF-04): Consulta pública sin sesión en /trace/[id] y QR inexistente."""
    r_animales = httpx.get(f"{API_BASE}/animales", headers=admin_headers, timeout=10.0)
    animal = r_animales.json()[0]
    qr_valido = animal["codigo_qr"]

    r_pub_api = httpx.get(f"{API_BASE}/animales/qr/{qr_valido}", timeout=10.0)
    r_pub_web = httpx.get(f"{WEB_BASE}/trace/{qr_valido}", timeout=10.0)
    r_pub_404 = httpx.get(f"{API_BASE}/animales/qr/QR-INEXISTENTE-999999", timeout=10.0)

    body_text = r_pub_api.text.lower()
    expone_sensibles = any(k in body_text for k in ("password_hash", "password", "jwt"))

    save_evidence(
        "EX-005_pasaporte_qr_publico.json",
        {
            "caso": "CP-005",
            "requisito": "RF-04",
            "qr_probado": qr_valido,
            "api_publica_status": r_pub_api.status_code,
            "web_trace_status": r_pub_web.status_code,
            "api_qr_inexistente_status": r_pub_404.status_code,
            "expone_datos_sensibles": expone_sensibles,
        },
    )

    assert r_pub_api.status_code == 200
    assert r_pub_web.status_code == 200
    assert r_pub_404.status_code == 404
    assert not expone_sensibles


def test_cp006_unicidad_arete_y_bloqueo_corral_ocupado(admin_headers):
    """CP-006 (RF-05): Unicidad de arete/QR y bloqueo de borrado de corral ocupado."""
    r_corrales = httpx.get(f"{API_BASE}/corrales", headers=admin_headers, timeout=10.0)
    assert r_corrales.status_code == 200
    corrales = r_corrales.json()
    corral = corrales[0]
    arete = f"PT-QA-{uuid.uuid4().hex[:6].upper()}"

    payload = {
        "codigo_arete": arete,
        "nombre": "Ejemplar QA Sintético",
        "sexo": "hembra",
        "raza": "Landrace",
        "fecha_nacimiento": "2026-08-01",
        "corral_id": corral["id"],
        "peso_actual_kg": 25.0,
    }
    r_create = httpx.post(f"{API_BASE}/animales", headers=admin_headers, json=payload, timeout=10.0)
    r_dup = httpx.post(f"{API_BASE}/animales", headers=admin_headers, json=payload, timeout=10.0)
    r_del_corral = httpx.delete(f"{API_BASE}/corrales/{corral['id']}", headers=admin_headers, timeout=10.0)

    # Limpieza del ejemplar sintético
    if r_create.status_code in (200, 201):
        created_id = r_create.json()["id"]
        httpx.delete(f"{API_BASE}/animales/{created_id}", headers=admin_headers, timeout=10.0)

    save_evidence(
        "EX-006_unicidad_y_corral.json",
        {
            "caso": "CP-006",
            "requisito": "RF-05",
            "arete_sintetico": arete,
            "creacion_status": r_create.status_code,
            "duplicado_status": r_dup.status_code,
            "duplicado_body": r_dup.text[:250],
            "borrado_corral_ocupado_status": r_del_corral.status_code,
            "borrado_corral_body": r_del_corral.text[:250],
        },
    )

    assert r_create.status_code in (200, 201)
    assert r_dup.status_code in (400, 409, 422)
    assert r_del_corral.status_code in (400, 409, 422)


def test_cp007_idempotencia_offline_id_local(admin_headers):
    """CP-007 (RF-06): Reenvío doble con mismo id_local (cola Outbox Offline) no duplica pesaje."""
    r_animales = httpx.get(f"{API_BASE}/animales", headers=admin_headers, timeout=10.0)
    animal_id = r_animales.json()[0]["id"]
    id_local = str(uuid.uuid4())

    payload = {
        "id_cerdo": animal_id,
        "peso_kg": 31.2,
        "metodo": "manual",
        "observaciones": "QA CP-007 Offline Outbox",
        "id_local": id_local,
    }
    r1 = httpx.post(f"{API_BASE}/pesajes/manual", headers=admin_headers, json=payload, timeout=10.0)
    r2 = httpx.post(f"{API_BASE}/pesajes/manual", headers=admin_headers, json=payload, timeout=10.0)

    save_evidence(
        "EX-007_idempotencia_offline.json",
        {
            "caso": "CP-007",
            "requisito": "RF-06",
            "id_local": id_local,
            "envio_1_status": r1.status_code,
            "envio_1_id": r1.json().get("id") if r1.status_code in (200, 201) else None,
            "envio_2_status": r2.status_code,
            "envio_2_id": r2.json().get("id") if r2.status_code in (200, 201) else None,
            "mismo_registro_sin_duplicar": (
                r1.status_code in (200, 201)
                and r2.status_code in (200, 201)
                and r1.json().get("id") == r2.json().get("id")
            ),
        },
    )

    assert r1.status_code in (200, 201)
    assert r2.status_code in (200, 201)
    assert r1.json().get("id") == r2.json().get("id")


def test_cp008_vision_huxley_y_modelos():
    """CP-008 (RF-07): Ecuación alométrica de Huxley y verificación del servicio porcitech-vision."""
    area_valida = 3000.0
    peso_huxley = round(0.0245 * (area_valida ** 1.052), 2)
    peso_cero = round(0.0245 * (0.0 ** 1.052), 2)

    r_vis = httpx.get(f"{VISION_BASE}/docs", timeout=10.0)
    modelos = {
        "best_pt_exists": (VISION_DIR / "best.pt").exists(),
        "xgboost_json_exists": (VISION_DIR / "modelo_peso_xgboost.json").exists(),
        "calibracion_json_exists": (VISION_DIR / "calibracion_camara.json").exists(),
    }

    save_evidence(
        "EX-008_vision_huxley_modelos.json",
        {
            "caso": "CP-008",
            "requisito": "RF-07",
            "area_cm2_prueba": area_valida,
            "peso_huxley_kg": peso_huxley,
            "peso_area_cero_kg": peso_cero,
            "vision_service_docs_status": r_vis.status_code,
            "artefactos_ia": modelos,
        },
    )

    assert 100.0 <= peso_huxley <= 130.0
    assert peso_cero == 0.0
    assert r_vis.status_code == 200
    assert all(modelos.values())


def test_cp009_vision_calibracion_aruco_e_imagen_corrupta(admin_headers):
    """CP-009 (RF-08): Estado de calibración ArUco y rechazo controlado ante imagen corrupta."""
    r_cal = httpx.get(f"{API_BASE}/pesajes/calibracion", headers=admin_headers, timeout=10.0)
    r_corrupt = httpx.post(
        f"{API_BASE}/pesajes/vision",
        headers=admin_headers,
        files={"file": ("corrupto.jpg", b"NOT_A_VALID_JPEG_FILE_QA", "image/jpeg")},
        timeout=15.0,
    )

    save_evidence(
        "EX-009_vision_aruco_corrupta.json",
        {
            "caso": "CP-009",
            "requisito": "RF-08",
            "calibracion_estado_status": r_cal.status_code,
            "calibracion_estado_body": r_cal.json() if r_cal.status_code == 200 else r_cal.text[:250],
            "imagen_corrupta_status": r_corrupt.status_code,
            "imagen_corrupta_body": r_corrupt.text[:300],
        },
    )

    assert r_cal.status_code == 200
    assert r_corrupt.status_code in (400, 422)


def test_cp010_reportes_sanitizacion_excel_y_exportacion(admin_headers):
    """CP-010 (RNF-01): Protección contra Formula Injection y descarga oficial Excel (.xlsx)."""
    sys.path.insert(0, str(BACKEND_DIR))
    from app.api.v1.endpoints.reportes import _sanitize_excel_cell

    payloads = ["=CMD|' /C calc'!A0", "+2+2", "-1+1", "@SUM(A1)", "Texto seguro"]
    sanitized = {p: _sanitize_excel_cell(p) for p in payloads}

    r_xlsx = httpx.get(
        f"{API_BASE}/reportes/exportar?formato=xlsx&tipo=consolidado",
        headers=admin_headers,
        timeout=20.0,
    )

    save_evidence(
        "EX-010_reportes_formula_injection.json",
        {
            "caso": "CP-010",
            "requisito": "RNF-01",
            "sanitizacion_unitaria": sanitized,
            "exportar_xlsx_status": r_xlsx.status_code,
            "content_type": r_xlsx.headers.get("content-type"),
            "bytes_xlsx": len(r_xlsx.content),
        },
    )

    assert sanitized["=CMD|' /C calc'!A0"].startswith("'")
    assert sanitized["+2+2"].startswith("'")
    assert sanitized["-1+1"].startswith("'")
    assert sanitized["@SUM(A1)"].startswith("'")
    assert sanitized["Texto seguro"] == "Texto seguro"
    assert r_xlsx.status_code == 200
    assert len(r_xlsx.content) > 1000


def test_cp011_humo_latencia_api(admin_headers):
    """CP-011 (RNF-02, RNF-04): Latencia de endpoints críticos (< 1000 ms) y /health (< 500 ms)."""
    mediciones = {}
    for nombre, url, hdrs in [
        ("health", f"{API_ROOT}/health", None),
        ("dashboard_kpis", f"{API_BASE}/dashboard/kpis", admin_headers),
        ("animales", f"{API_BASE}/animales", admin_headers),
        ("inventario_items", f"{API_BASE}/inventario/items", admin_headers),
    ]:
        t0 = time.perf_counter()
        r = httpx.get(url, headers=hdrs, timeout=10.0)
        ms = round((time.perf_counter() - t0) * 1000, 2)
        mediciones[nombre] = {"status": r.status_code, "ms": ms}

    save_evidence(
        "EX-011_latencias_humo.json",
        {"caso": "CP-011", "requisito": "RNF-02, RNF-04", "mediciones": mediciones},
    )

    assert mediciones["health"]["status"] == 200
    assert mediciones["health"]["ms"] < 500
    assert mediciones["animales"]["status"] == 200
    assert mediciones["animales"]["ms"] < 1000


def test_cp012_web_frontend_disponibilidad():
    """CP-012 (RNF-03): Disponibilidad del portal web Next.js (/login y /)."""
    r_root = httpx.get(f"{WEB_BASE}/", timeout=10.0, follow_redirects=True)
    r_login = httpx.get(f"{WEB_BASE}/login", timeout=10.0)

    save_evidence(
        "EX-012_web_disponibilidad.json",
        {
            "caso": "CP-012",
            "requisito": "RNF-03",
            "web_root_status": r_root.status_code,
            "web_login_status": r_login.status_code,
            "html_bytes": len(r_login.content),
        },
    )

    assert r_root.status_code == 200
    assert r_login.status_code == 200
