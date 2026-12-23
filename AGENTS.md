# AGENTS.md: pysmwcentral

Python client for the JSON interface of smwcentral.net (`ajax.php`, no key). Python 3.11 or later. Start at [docs/index.md](docs/index.md).

## Layout

| Path | Role |
| --- | --- |
| `pysmwcentral/transport.py` | Shared session, delay (2 s), retry on 429, `get_json` |
| `pysmwcentral/sections.py` | `list_section`, `browse`, `iter_hacks`, `search` |
| `pysmwcentral/hack.py` | `get_hack`, `find_hack` |
| `pysmwcentral/models.py` | `Hack`, `SectionList`, `Author` |
| `pysmwcentral/ids.py` | `hack_to_extra`, `id_from_url` |
| `pysmwcentral/dataset.py` | JSONL export |
| `examples/` | Scripts that ask the live site |

## Tests

```bash
pytest -m "not live"
```

The offline tests replay the cassettes in `tests/cassettes/`. `tests/conftest.py` calls `use_requests(True)`, because `vcrpy` intercepts `requests` only. To record again, delete the cassettes and set `SMWC_TEST_DELAY=3`, which keeps the recording under the rate limit.

The examples of the README and `docs/` are checked by the shared checker in [LeMetadatarr/.github](https://github.com/LeMetadatarr/.github). CI calls it in `.github/workflows/docs.yml`.

## Rules

- `fields` keys are different for each section. Add a property only for a key that the code reads.
- `set_delay`, `reset_session` and `use_requests` change module globals.
- Never edit `pysmwcentral/version.py` or `CHANGELOG.md`. The release workflows write them.
