# pysmwcentral
<!-- agent-hint
covers: what pysmwcentral is, how to install it and one first run
source: pysmwcentral/__init__.py, pysmwcentral/transport.py, pyproject.toml
generated: no
verify: python ../.github/scripts/check_examples.py
see: docs/index.md
-->

pysmwcentral is a Python client for the JSON interface of [SMW Central](https://www.smwcentral.net), a site for Super Mario World and related ROM hacks, music, graphics and tools. It lists the sections of the site, fetches one file record by its id, and writes JSONL files. It needs no key.

SMW Central does not document this interface, so it can change without notice. The library does not download or patch files, submit files or log in.

You are responsible for the terms of [SMW Central](https://www.smwcentral.net).

## Install

You need Python 3.11 or later. pysmwcentral is not on PyPI, so install from a clone.

```bash
git clone https://github.com/LeMetadatarr/pysmwcentral
cd pysmwcentral
uv venv
source .venv/bin/activate
uv pip install --prerelease=allow .
```

The extra `stealth` (`".[stealth]"` in place of `.`) adds `curl_cffi`, so requests carry the TLS fingerprint of a browser. See [the stealth extra](docs/sections.md#the-stealth-extra).

## Quickstart

This example runs offline: it gives the client a made-up reply in place of the site.

```python
import pysmwcentral
from pysmwcentral import transport

reply = {"id": 1, "name": "Sample Hack", "authors": [{"id": 2, "name": "Ann"}], "fields": {"type": "Standard", "length": "7 exit(s)"}}
transport.get_json = lambda action, params=None: reply

hack = pysmwcentral.get_hack(1)
print(hack.name, hack.author_names, hack.type, hack.length)
```

```text
Sample Hack ['Ann'] Standard 7
```

Against the site, the same calls need no setup.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Documentation index](docs/index.md) | The reading order |
| [List and fetch](docs/sections.md) | Sections, pages, search, errors and rate limit |
| [Records and export](docs/dataset.md) | Fields, external IDs, JSONL export |

## License

The code is Apache-2.0. The authors of the files on SMW Central keep the rights to them.
