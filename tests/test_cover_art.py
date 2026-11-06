"""cover_art backend chain — no network: requests is monkeypatched."""
import base64
import io

import pytest
from PIL import Image

import cover_art


def _jpeg(w=1024, h=1024, color=(200, 120, 40)) -> bytes:
    buf = io.BytesIO()
    Image.new("RGB", (w, h), color).save(buf, format="JPEG")
    return buf.getvalue()


class _Resp:
    def __init__(self, status=200, json_body=None, content=b"", ctype="image/jpeg"):
        self.status_code = status
        self._json = json_body
        self.content = content
        self.headers = {"content-type": ctype}
        self.text = str(json_body)

    def json(self):
        return self._json

    def raise_for_status(self):
        if self.status_code >= 400:
            raise RuntimeError(f"{self.status_code} Client Error")


@pytest.fixture
def cf_env(monkeypatch):
    monkeypatch.setenv("CLOUDFLARE_ACCOUNT_ID", "acct")
    monkeypatch.setenv("CLOUDFLARE_AI_TOKEN", "tok")


def test_cloudflare_decodes_base64_and_never_sends_seed(cf_env, monkeypatch, tmp_path):
    sent = {}

    def fake_post(url, headers, json, timeout):
        sent.update(url=url, headers=headers, body=json)
        return _Resp(json_body={"result": {"image": base64.b64encode(_jpeg()).decode()}})

    monkeypatch.setattr(cover_art.requests, "post", fake_post)
    path, used = cover_art.generate_cover("p", out_path=str(tmp_path / "c.jpg"), seed=5)
    assert used == "cloudflare"
    assert "seed" not in sent["body"]  # the Workers AI schema 400s on it
    assert sent["headers"]["Authorization"] == "Bearer tok"
    assert "/accounts/acct/ai/run/@cf/black-forest-labs/flux-1-schnell" in sent["url"]
    assert Image.open(path).size == (1024, 1024)


def test_falls_back_to_pollinations_on_cloudflare_error(cf_env, monkeypatch, tmp_path):
    monkeypatch.setattr(
        cover_art.requests, "post",
        lambda *a, **k: _Resp(status=429, json_body={"errors": [{"message": "quota"}]}),
    )
    monkeypatch.setattr(cover_art.requests, "get", lambda *a, **k: _Resp(content=_jpeg()))
    path, used = cover_art.generate_cover("p", out_path=str(tmp_path / "c.jpg"))
    assert used == "pollinations"


def test_unconfigured_cloudflare_is_skipped(monkeypatch, tmp_path):
    monkeypatch.delenv("CLOUDFLARE_ACCOUNT_ID", raising=False)
    monkeypatch.delenv("CLOUDFLARE_AI_TOKEN", raising=False)

    def no_post(*a, **k):
        raise AssertionError("must not call Cloudflare without credentials")

    monkeypatch.setattr(cover_art.requests, "post", no_post)
    monkeypatch.setattr(cover_art.requests, "get", lambda *a, **k: _Resp(content=_jpeg()))
    _, used = cover_art.generate_cover("p", out_path=str(tmp_path / "c.jpg"))
    assert used == "pollinations"


def test_all_backends_fail_reports_each(cf_env, monkeypatch):
    monkeypatch.setattr(
        cover_art.requests, "post",
        lambda *a, **k: _Resp(status=500, json_body={"errors": [{"message": "boom"}]}),
    )
    monkeypatch.setattr(cover_art.requests, "get", lambda *a, **k: _Resp(status=402))
    with pytest.raises(RuntimeError) as e:
        cover_art.generate_cover("p")
    assert "cloudflare: Cloudflare 500: boom" in str(e.value)
    assert "pollinations:" in str(e.value)


def test_named_backend_runs_only_that_one(cf_env, monkeypatch):
    monkeypatch.setattr(cover_art.requests, "post", lambda *a, **k: _Resp(status=500, json_body={}))

    def no_get(*a, **k):
        raise AssertionError("pollinations must not run when cloudflare is named")

    monkeypatch.setattr(cover_art.requests, "get", no_get)
    with pytest.raises(RuntimeError):
        cover_art.generate_cover("p", backend="cloudflare")


def test_pollinations_crop_removes_bottom_strip_and_stays_square():
    # Bottom 8% black "watermark strip" on a white image: after the crop, no black remains.
    im = Image.new("RGB", (1000, 1000), (255, 255, 255))
    im.paste((0, 0, 0), (0, 920, 1000, 1000))
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    out = Image.open(io.BytesIO(cover_art._square(buf.getvalue(), 1024, crop=0.08)))
    assert out.size == (1024, 1024)
    assert min(out.convert("L").getdata()) > 200
