import secrets


def gen_token():
    return f"TOKEN_{secrets.token_hex(8)}"


def test_gen_token(monkeypatch):
    monkeypatch.setattr("secrets.token_hex", lambda _: "feedfacecafebeef")
    assert gen_token() == f"TOKEN_{'feedfacecafebeef'}"
