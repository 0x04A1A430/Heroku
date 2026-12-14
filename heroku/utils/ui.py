"""Текстовый стиль модулей: короткие домашние сообщения в одном оформлении.

Правила стиля (соблюдать во всех модулях):
- тон домашний, но без воды: строчная первая буква, одна мысль на строку;
- маркер статуса — ровно один premium-эмодзи из ICON_* в начале;
- каомодзи — одно на сообщение, в конце фразы (``{k}``/``k()``);
- строк данных максимум три: поля склеивать ``grp(kv(...), kv(...))``,
  одиночная пара — ``row``; всё, что не влезло, — в ``note`` одной фразой;
- по умолчанию — ``brief``: живая фраза строчными без пустых строк и списков,
  остальные строки — обычная проза через «·», без «label — value»;
- значения — в ``<code>``, лимиты и причины — в ``<blockquote>``;
- последняя строка — ``подробнее: /команда``, если есть что пояснить.

Модули импортируют::

    from ..utils.ui import ICON_OK, brief, card, err, grp, k, kv, ok, row
"""

from __future__ import annotations

import random
from typing import Any, Iterable

from .entity import escape_html

# premium-эмодзи: id взяты из реальных паков, обычные Unicode-эмодзи в текстах
# модулей не используются.
ICON_OK = '<tg-emoji emoji-id="5776375003280838798">✅</tg-emoji>'
ICON_ERROR = '<tg-emoji emoji-id="5778527486270770928">❌</tg-emoji>'
ICON_WARN = '<tg-emoji emoji-id="5881702736843511327">⚠️</tg-emoji>'
ICON_INFO = '<tg-emoji emoji-id="5879785854284599288">ℹ️</tg-emoji>'
ICON_HELP = '<tg-emoji emoji-id="5873121512445187130">❓</tg-emoji>'
ICON_TIME = '<tg-emoji emoji-id="5985616167740379273">⏰</tg-emoji>'
ICON_STOP = '<tg-emoji emoji-id="5778550614669660455">⏲</tg-emoji>'
ICON_LOCK = '<tg-emoji emoji-id="5832546462478635761">🔒</tg-emoji>'
ICON_SHIELD = '<tg-emoji emoji-id="5926783847453692661">🛡️</tg-emoji>'
ICON_BAN = '<tg-emoji emoji-id="5872829476143894491">🚫</tg-emoji>'
ICON_TRASH = '<tg-emoji emoji-id="5879896690210639947">🗑</tg-emoji>'
ICON_BOX = '<tg-emoji emoji-id="5924720918826848520">📦</tg-emoji>'
ICON_VIDEO = '<tg-emoji emoji-id="5836749569014109509">📺</tg-emoji>'
ICON_DOWN = '<tg-emoji emoji-id="5886451926995833684">⬇️</tg-emoji>'
ICON_UP = '<tg-emoji emoji-id="6005807101056651268">⬆️</tg-emoji>'
ICON_MUSIC = '<tg-emoji emoji-id="5909015791088439934">🎙</tg-emoji>'
ICON_PHOTO = '<tg-emoji emoji-id="5846024087033353251">📷</tg-emoji>'
ICON_PIN = '<tg-emoji emoji-id="5908961403917570106">📌</tg-emoji>'
ICON_USERS = '<tg-emoji emoji-id="5915556996215476302">👥</tg-emoji>'
ICON_USER = '<tg-emoji emoji-id="5771887475421090729">👤</tg-emoji>'
ICON_CROWN = '<tg-emoji emoji-id="5807868868886009920">👑</tg-emoji>'
ICON_STATS = '<tg-emoji emoji-id="5877485980901971030">📊</tg-emoji>'
ICON_GROW = '<tg-emoji emoji-id="5776219138917668486">📈</tg-emoji>'
ICON_GEAR = '<tg-emoji emoji-id="5877260593903177342">⚙️</tg-emoji>'
ICON_NOTE = '<tg-emoji emoji-id="5886330010054168711">📝</tg-emoji>'
ICON_HOME = '<tg-emoji emoji-id="5967822972931542886">🏠</tg-emoji>'
ICON_STAR = '<tg-emoji emoji-id="5958376256788502078">⭐</tg-emoji>'
ICON_FOLDER = '<tg-emoji emoji-id="5883973610606956186">🗂</tg-emoji>'
ICON_BOLT = '<tg-emoji emoji-id="5843553939672274145">⚡</tg-emoji>'

_KMJ = (
    "( • ᴖ • ｡)",
    "(ᵔᵕᵔ)◜",
    "(´・ω・`)",
    "(￣▽￣)",
    "(・ω・)",
    "(ᵕ—ᴗ—)",
    "(¬‿¬)",
    "(￣ヘ￣)",
    "(๑•̀ㅂ•́)و",
    "(•‿•)",
    "(˙▿˙)",
    "(・_・;)",
    "(╯°□°)╯",
    "(´｡• ᵕ •｡`)",
    "(๑ᵕ⌓ᵕ̤)",
    "(ᵔᴥᵔ)",
)


def esc(value: Any) -> str:
    """Экранирование подставляемого текста: в сообщениях всегда HTML."""
    return escape_html(str(value))


def k() -> str:
    """Случайное каомодзи (экранированное) — ровно одно на сообщение."""
    return esc(random.choice(_KMJ))


def note(text: str) -> str:
    """Пояснение одной строкой: причина, лимит, что сделать."""
    return f"<blockquote>{text}</blockquote>"


def row(label: str, value: Any) -> str:
    """Пара «подпись значение» строчными — как в обычной переписке."""
    return f"{esc(label)} <code>{esc(value)}</code>"


def kv(label: str, value: Any) -> str:
    """Пара «label значение» без тире — для склейки нескольких в строку."""
    return f"{esc(label)} <code>{esc(value)}</code>"


def grp(*cells: str) -> str:
    """Несколько пар в одну строку через « · »: главный способ ужать карточку."""
    return " · ".join(cell for cell in cells if cell)


def brief(
    icon: str, head: str, *lines: str, kao: str | None = None
) -> str:
    """Живое короткое сообщение: фраза-статус и до трёх строк прозы под ней.

    Никаких пустых строк и списков «label — value»: так пишут другу,
    а не в поддержку. Каомодзи — одно, в конце первой строки.
    """
    body = [part for part in lines if part]
    text = f"{icon} {head} {kao or k()}"
    if body:
        text += "\n\n" + "\n".join(body)
    return text


def line(icon: str, text: str, kao: str | None = None) -> str:
    """Первая строка сообщения: маркер статуса, мысль и каомодзи.

    ``kao=""`` — без каомодзи (для ошибок: там оно лишнее).
    """
    tail = k() if kao is None else kao
    return " ".join(part for part in (icon, text, tail) if part)


def card(
    icon: str,
    text: str,
    hint: str | None = None,
    rows: Iterable[str] | None = None,
    more: str | None = None,
    kao: str | None = None,
) -> str:
    """Минимальная карточка: строка-статус, необязательное пояснение, список."""
    parts = [line(icon, text, kao)]
    if hint:
        parts.append(note(hint))
    if rows:
        parts.append(" · ".join(rows))
    if more:
        parts.append(f"подробнее: {more}")
    return "\n\n".join(parts)


def ok(text: str, hint: str | None = None, rows: Iterable[str] | None = None,
       more: str | None = None, kao: str | None = None) -> str:
    return card(ICON_OK, text, hint, rows, more, kao)


def err(text: str, hint: str | None = None, rows: Iterable[str] | None = None,
        more: str | None = None, kao: str | None = "") -> str:
    return card(ICON_ERROR, text, hint, rows, more, kao)


def warn(text: str, hint: str | None = None, rows: Iterable[str] | None = None,
         more: str | None = None, kao: str | None = "") -> str:
    return card(ICON_WARN, text, hint, rows, more, kao)


def info(text: str, hint: str | None = None, rows: Iterable[str] | None = None,
         more: str | None = None, kao: str | None = None) -> str:
    return card(ICON_INFO, text, hint, rows, more, kao)
