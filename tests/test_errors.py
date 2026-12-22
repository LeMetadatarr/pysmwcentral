"""An error or a changed reply raises; it is never an empty result."""
import json

import pytest
import requests

import pysmwcentral
from pysmwcentral import transport

ROW = {"id": 7, "section": "smwhacks", "name": "Kaizo"}
PAGE = {"data": [ROW], "current_page": 1, "last_page": 1}


class Session:
    def __init__(self, body, status=200):
        self.body, self.status, self.asked = body, status, []

    def get(self, url, **kwargs):
        self.asked.append(kwargs)
        resp = requests.Response()
        resp.status_code = self.status
        resp._content = self.body.encode() if isinstance(self.body, str) else json.dumps(self.body).encode()
        return resp


@pytest.fixture
def serve(monkeypatch):
    def _serve(body, status=200):
        session = Session(body, status)
        monkeypatch.setattr(transport, "get_session", lambda: session)
        return session

    return _serve


@pytest.mark.parametrize("body, status", [("<html>down</html>", 200), ("<title>Just a moment...</title>", 403),
                                          ({"error": "maintenance"}, 200), ([], 200)],
                         ids=["html", "challenge", "error object", "empty list"])
def test_find_hack_raises_on_a_reply_that_is_not_a_hack(serve, body, status):
    serve(body, status)
    with pytest.raises((RuntimeError, requests.HTTPError)):
        pysmwcentral.find_hack(1)


@pytest.mark.parametrize("body, status", [(None, 200), ({}, 404)], ids=["null", "404"])
def test_find_hack_gives_none_for_an_unknown_id(serve, body, status):
    serve(body, status)
    assert pysmwcentral.find_hack(1) is None


@pytest.mark.parametrize("body", ["<html>down</html>", None, {}, [], {"items": []},
                                  {"data": None, "last_page": 1}, {"data": [{"title": "x"}], "last_page": 1},
                                  {"data": [ROW]}],
                         ids=["html", "null", "empty object", "list", "renamed", "null data", "row without id",
                              "no pagination"])
def test_a_listing_that_cannot_be_read_raises(serve, body):
    serve(body)
    with pytest.raises(pysmwcentral.SMWCentralError):
        pysmwcentral.list_section("smwhacks")


def test_a_page_without_rows_is_an_empty_list(serve):
    serve({"data": [], "current_page": 1, "last_page": 1})
    assert list(pysmwcentral.iter_hacks()) == []


def test_each_request_has_a_timeout(serve):
    session = serve(PAGE)
    pysmwcentral.list_section("smwhacks")
    assert session.asked[0]["timeout"] == 30
    session.timeout = 5
    pysmwcentral.list_section("smwhacks")
    assert session.asked[1]["timeout"] == 5


def test_crawl_gives_the_hacks(serve):
    serve(PAGE)
    assert [d["id"] for d in pysmwcentral.crawl(["smwhacks"])] == [7]
