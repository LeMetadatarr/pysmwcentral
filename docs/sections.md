# List and fetch
<!-- agent-hint
covers: the calls, their errors, the rate limit, the session and the requests they send
source: pysmwcentral/sections.py, pysmwcentral/hack.py, pysmwcentral/transport.py, pysmwcentral/__init__.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: dataset.md
-->

## Calls

| Call | Returns |
| :--- | :--- |
| `list_section(section="smwhacks", page=1, order_by="date", direction="desc", moderated=0)` | One `SectionList` |
| `browse(section, page, order_by, direction)` | The same, without `moderated` |
| `iter_hacks(section, order_by, direction, max_hacks=0, start_page=1)` | One `Hack` at a time, over the pages |
| `search(query, section, order_by, direction, max_hacks=0)` | The `Hack` objects whose name or tags hold `query` |
| `get_hack(id)` | One `Hack`, or an error |
| `find_hack(id)` | One `Hack`, or `None` |
| `crawl(sections=None, *, seen=None, max_entries=0)` | One `dict` for each entry, by default of all sections |

`SECTIONS` holds the section names, `ORDER_BY` the sort keys and `DIRECTIONS` the two directions. The client does not check your values. `moderated=1` asks for moderated entries only.

A `SectionList` can be looped over and has a length. It has `total`, `per_page`, `current_page`, `last_page`, `from_`, `to` and `has_next`.

`search` filters in your program: it reads the section page by page, from the first one, and ignores letter case. Set `max_hacks`, or it reads the whole section.

```python
import pysmwcentral
from pysmwcentral import transport

def fake(action, params=None):
    page = params["n"]
    names = {1: ["Easy Island", "Kaizo Cave"], 2: ["Kaizo Sky"]}[page]
    return {"data": [{"id": page * 10 + i, "name": n} for i, n in enumerate(names)], "current_page": page, "last_page": 2}

transport.get_json = fake

print([hack.name for hack in pysmwcentral.search("kaizo")])
print([hack.name for hack in pysmwcentral.iter_hacks(max_hacks=2)])
```

```text
['Kaizo Cave', 'Kaizo Sky']
['Easy Island', 'Kaizo Cave']
```

## Errors

| Case | What you get |
| :--- | :--- |
| Unknown id, `get_hack` | `pysmwcentral.HackNotFound` |
| Unknown id, `find_hack` | `None` |
| An id that is not a number | `ValueError` |
| Other HTTP error | `requests.HTTPError` |
| A bot challenge page | `RuntimeError` |
| A reply that is not JSON, or not a hack or a section page | `pysmwcentral.SMWCentralError` |
| A network error or a timeout | An `OSError`: a `requests` exception, or a `curl_cffi` one with the `stealth` extra |

`SMWCentralError` is a `RuntimeError`, and `HackNotFound` is a `SMWCentralError`. `find_hack` returns `None` only for an unknown id. Every other failure raises.

An empty `SectionList` means that the section page in the reply holds no entries.

## Rate limit

The site answers 429 when requests come too fast. The client waits 2 seconds between requests; `set_delay(seconds)` changes this for the whole process. On 429 it tries up to 8 more times, and waits 5, 10, 20, 40, 80, 160, 300 and 300 seconds. So a call can take 15 minutes before it raises `requests.HTTPError`.

With `SMWC_PROXY_ON_429=1` and the `anon` extra (`anon_requests`), the client then tries public SOCKS5 proxies, 5 times or the number in `SMWC_PROXY_RETRIES`.

## Session

The client uses one `CloudflareSession` from `unblock_requests`, a `requests.Session` subclass. `transport.get_session()` returns it: set `timeout` (seconds) or `proxies` there. The default timeout is 30 seconds. It also reads `HTTP_PROXY` and `HTTPS_PROXY`. `use_requests()` changes to a plain `requests.Session`, and `reset_session()` drops the current one.

## The stealth extra

`uv pip install --prerelease=allow ".[stealth]"` in the clone adds `curl_cffi`. The session then sends each request with the TLS fingerprint of a browser. A network error or a timeout is then a `curl_cffi` exception, which `except requests.RequestException` does not catch. Catch `OSError` to cover both. `use_requests()` does not use `curl_cffi`.

## What the client sends

Each call is a `GET` of `https://www.smwcentral.net/ajax.php`.

| `a` | Other parameters |
| :--- | :--- |
| `getsectionlist` | `s` section, `n` page, `o` sort key, `d` direction, `u` moderated |
| `getfile` | `id`, and `v=2` for the full record |

`get_json(action, params)` sends an action and returns the decoded JSON.

---
[Home](index.md) · [Next →](dataset.md)
