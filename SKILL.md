---
name: pysmwcentral
description: Search SMW Central hacks and resources for users who cannot navigate the website.
---
# pysmwcentral skill

Use this skill when a user asks to find or hear about ROM hacks, graphics, music, patches, sprites or tools on SMW Central, and cannot, or chooses not to, navigate the website.

## Install

pysmwcentral is not on PyPI. Install it from a clone, as the [README](README.md#install) shows.

## Operations

| Request of the user | Call |
| :--- | :--- |
| "Show me the newest hacks" | `list_section("smwhacks")` |
| "Find kaizo hacks" | `search("kaizo", max_hacks=5)` |
| One file by its number | `get_hack(hack_id)` |
| Music, graphics and other sections | the same calls, with a name from `SECTIONS` |

See [List and fetch](docs/sections.md) and [Records and export](docs/dataset.md).

## Errors

- A message that starts with `Hack not found` means that the id is unknown.
- Another error means that the site did not answer. Do not say that there is no match.
- A call can wait for minutes when the site limits the rate. Tell the user.

## Speak the results

- Say name, authors, rating, type and number of exits.
- Offer the description, and read it when the user asks.
- For a download, give the address. The library does not download or patch files.
