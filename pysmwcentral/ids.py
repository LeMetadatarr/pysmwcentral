"""External-ID helpers for SMW Central objects.

These functions convert :class:`~pysmwcentral.models.Hack` instances into a flat
``str -> str`` dict of namespaced external IDs anchored on the canonical
``smwcentral_id``.  Keys are namespaced with ``smwcentral_`` and can be used
for cross-referencing across data sources.
"""
from __future__ import annotations

import re
from typing import Optional

from pysmwcentral.models import Hack


def id_from_url(url: str) -> Optional[str]:
    """Extract an SMW Central file id from a URL.

    A profile or forum address names another thing and gives no id. The address
    of another site gives an id only in the ``?p=section&a=details&id=<id>``
    file-page form, so a mirror gives it too. A ``web.archive.org`` copy gives what
    the archived address gives. The
    ``dl.smwcentral.net/<id>/...`` download form gives the id as well.

    Args:
        url: Any URL.

    Returns:
        The numeric id as a string, or ``None`` if the URL has none.
    """
    if not url:
        return None
    m = re.search(r"[?&]id=(\d+)", url)
    if m and not re.search(r"[?&]p=(profile|viewthread|viewforum|thread|forum)(?=[&#]|$)", url):
        # an archived copy names what the address inside it names
        page = re.sub(r"^(?:https?:)?//web\.archive\.org/(?:(?:web/)?(?:[\d*][^/]*/)?(?=https?://)|web/[^/]+/)",
                      "", url, flags=re.I)
        site = re.match(r"(?:[a-z]+:)?//([^/?#]*)", page, re.I)
        if (not site or re.search(r"(^|[.@])smwcentral\.net(:\d+)?$", site[1], re.I)
                or all(re.search(rf"[?&]{part}(?=[&#]|$)", url)
                       for part in ("p=section", "a=details"))):
            return m.group(1)
    m = re.search(r"dl\.smwcentral\.net/(\d+)/", url)
    return m.group(1) if m else None


def hack_to_extra(hack: Hack) -> dict:
    """Convert a :class:`~pysmwcentral.models.Hack` to a flat external-ID dict.

    Returns a flat ``str -> str`` dict of namespaced external IDs anchored on
    ``smwcentral_id``, suitable for cross-referencing this record across data
    sources.

    Keys written:

    - ``smwcentral_id`` — canonical SMW Central file id (anchor)
    - ``smwcentral_url`` — canonical file page URL
    - ``smwcentral_section`` — section id (e.g. ``smwhacks``)
    - ``smwcentral_name`` — hack title
    - ``smwcentral_authors`` — comma-joined author names
    - ``smwcentral_type`` — hack type
    - ``smwcentral_difficulty`` — difficulty
    - ``smwcentral_length`` — exit / star count (str)
    - ``smwcentral_rating`` — rating (str)
    - ``smwcentral_downloads`` — download count (str)
    - ``smwcentral_tags`` — comma-joined tags
    - ``smwcentral_download`` — direct download URL
    """
    extra: dict = {
        "smwcentral_id": str(hack.id),
        "smwcentral_url": hack.url,
    }
    if hack.section:
        extra["smwcentral_section"] = hack.section
    if hack.name:
        extra["smwcentral_name"] = hack.name
    if hack.author_names:
        extra["smwcentral_authors"] = ", ".join(hack.author_names)
    if hack.type:
        extra["smwcentral_type"] = hack.type
    if hack.difficulty:
        extra["smwcentral_difficulty"] = hack.difficulty
    if hack.length:
        extra["smwcentral_length"] = str(hack.length)
    if hack.rating:
        extra["smwcentral_rating"] = str(hack.rating)
    if hack.downloads:
        extra["smwcentral_downloads"] = str(hack.downloads)
    if hack.tags:
        extra["smwcentral_tags"] = ", ".join(hack.tags)
    if hack.download_url:
        extra["smwcentral_download"] = hack.download_url
    return extra
