import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import app as app_module  # noqa: E402


def test_get_cart_after_post_returns_total():
    app_module.CART.clear()
    app_module.app.config["TESTING"] = False
    app_module.app.config["PROPAGATE_EXCEPTIONS"] = False
    client = app_module.app.test_client()
    try:
        r = client.post("/cart", json={"sku": "A1", "price": "10.50", "qty": 2})
        assert r.status_code == 201
        r = client.get("/cart")
        assert r.status_code == 200, f"GET /cart returned {r.status_code}"
        assert r.get_json()["total"] == 21.0
    finally:
        app_module.CART.clear()
