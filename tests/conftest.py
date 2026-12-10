import threading

import pytest
from werkzeug.serving import make_server

from app.api import app, items


@pytest.fixture
def api_url():
    original_items = {
        item_id: item.copy()
        for item_id, item in items.items()
    }

    server = make_server("127.0.0.1", 0, app)
    thread = threading.Thread(target=server.serve_forever)
    thread.start()

    host, port = server.server_address

    yield f"http://{host}:{port}"

    server.shutdown()
    thread.join(timeout=5)

    items.clear()
    items.update(original_items)