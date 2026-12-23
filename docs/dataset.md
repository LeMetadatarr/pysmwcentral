# Records and export
<!-- agent-hint
covers: the fields of a record, the external ID dict and the JSONL export
source: pysmwcentral/models.py, pysmwcentral/ids.py, pysmwcentral/dataset.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: sections.md
-->

## Hack

Lists and single records give the same `Hack` class.

| Field | Type |
| :--- | :--- |
| `id` | `int` |
| `section`, `name`, `download_url` | `str` |
| `authors` | `list[Author]`, each with `id`, `name`, `url` |
| `rating` | `float` |
| `downloads`, `size` | `int` |
| `tags`, `images` | `list[str]` |
| `submitted_at`, `moderated_at` | `int`, Unix time |
| `moderated` | `bool` |
| `obsoleted_by` | `int` or `None` |
| `fields`, `raw_fields` | `dict`, different for each section |

A number that the reply does not have is 0. The properties `type`, `difficulty`, `description` (`str`), `length` (`int`), `demo` (`bool`), `author_names` and `url` read from these fields. `as_dict` is a property that gives a `dict`.

## External IDs

`hack_to_extra(hack)` gives a `str` to `str` dict. It always has `smwcentral_id` and `smwcentral_url`, and it has the other `smwcentral_` keys when the value is not empty. `id_from_url(url)` returns the digits of the `id` parameter of an address, or of the path of a `dl.smwcentral.net` address, and `None` when there are none. An address with the host of another site gives `None`. It does not check the page: a profile address gives the id of a user ([issue 16](https://github.com/LeMetadatarr/pysmwcentral/issues/16)).

```python
import pysmwcentral

hack = pysmwcentral.Hack(id=5, name="Sample Hack")
print(pysmwcentral.hack_to_extra(hack)["smwcentral_url"])
print(pysmwcentral.id_from_url("https://dl.smwcentral.net/5/sample.zip"))
```

```text
https://www.smwcentral.net/?p=section&a=details&id=5
5
```

## Export to JSONL

```bash
python -m pysmwcentral.dataset hacks --section smwhacks --out hacks.jsonl --limit 100
```

`--delay` sets the seconds between requests, and `--quiet` stops the progress lines. From Python, use `dataset.iter_rows("hacks", section=..., limit=...)` or `dataset.export_jsonl("hacks", path, section=..., limit=...)`.

`hacks` is the only config name, for every section. A row holds the metadata, the page address, the download address and the external ID dict in `extra`. The export downloads no file. It overwrites its output and cannot continue a stopped run.

---
[← List and fetch](sections.md) · [Home](index.md)
