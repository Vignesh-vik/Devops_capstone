import importlib
import app


def test_home_route(tmp_path, monkeypatch):
    monkeypatch.setenv("DATA_DIR", str(tmp_path))
    importlib.reload(app)

    response = app.app.test_client().get("/")

    assert response.status_code == 200
    assert (tmp_path / "visits.txt").read_text() == "1"
