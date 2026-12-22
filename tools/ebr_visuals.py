"""Small, opt-in Markdown figures. No JS, external dependencies or HTML in inputs."""
import html
import json
import math
import re

DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")

def esc(value):
    return html.escape(str(value), quote=True)

def string(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("figure text must be a nonempty string")
    return esc(value)

def figure(spec, lang):
    if not isinstance(spec, dict):
        raise ValueError("figure must be a JSON object")
    kind = spec.get("type")
    title, caption = string(spec.get("title")), string(spec.get("caption"))
    if kind == "burden":
        return burden(spec, lang, title, caption)
    allowed = {"type", "title", "caption", "items"}
    if kind == "bars":
        allowed.add("unit")
    if set(spec) - allowed:
        raise ValueError("unknown figure field(s): " + ", ".join(sorted(set(spec) - allowed)))
    rows = spec.get("items")
    if not isinstance(rows, list) or not 2 <= len(rows) <= 20:
        raise ValueError("figure needs 2–20 items")
    if kind not in ("timeline", "process", "bars", "comparison"):
        raise ValueError("type must be timeline, process, bars or comparison")
    if any(not isinstance(row, list) or len(row) != 2 for row in rows):
        raise ValueError("each item must be a two-element array")
    labels = [string(row[0]) for row in rows]
    if kind == "bars":
        unit = string(spec.get("unit"))
        values = [row[1] for row in rows]
        if any(type(v) not in (float, int) or not math.isfinite(v) or v < 0 for v in values):
            raise ValueError("bars require finite, nonnegative numeric values")
        maximum = max(values) or 1
        def fmt(v):
            s = str(v)
            return s.translate(DIGITS) if lang == "bn" else s
        body = '<p class="ev-unit">' + unit + '</p><ul class="ev-compact-bars">'
        for label, v in zip(labels, values):
            body += (f'<li><div class="ev-label"><span>{label}</span><strong>{esc(fmt(v))}</strong></div>'
                     f'<div class="ev-track" aria-hidden="true"><div class="ev-bar" style="width:{100*(v/maximum):.6f}%"></div></div></li>')
        body += '</ul>'
        signature = (kind, tuple(values))
    else:
        details = [string(row[1]) for row in rows]
        tag = "ul" if kind == "comparison" else "ol"
        body = f'<{tag} class="ev-compact-{kind}">' + "".join(
            f'<li><strong>{label}</strong><span>{detail}</span></li>' for label, detail in zip(labels, details)
        ) + f'</{tag}>'
        signature = (kind, len(rows))
    return (f'<figure class="editorial-visual ev-science ev-compact" data-editorial-visual="{kind}">'
            f'<strong class="ev-title">{title}</strong>{body}<figcaption>{caption}</figcaption></figure>'), signature

def burden(spec, lang, title, caption):
    """Illustrative cost calculator, using the existing progressive-enhancement JS."""
    keys = ("visits", "fare", "income", "fees")
    if set(spec) != {"type", "title", "caption", *keys}:
        raise ValueError("burden requires visits, fare, income, fees, title and caption")
    values = [spec[k] for k in keys]
    if any(type(v) is not int or not 0 <= v <= 1000000 for v in values):
        raise ValueError("burden defaults must be integers between 0 and 1000000")
    visits, fare, income, fees = values
    bn = lang == "bn"
    labels = ("অফিসে যাওয়ার সংখ্যা", "প্রতি যাতায়াতের খরচ (৳)", "প্রতিবার আয়হানি (৳)", "অন্যান্য মোট খরচ (৳)") if bn else (
        "Office visits", "Transport per visit (৳)", "Lost income per visit (৳)", "Other total costs (৳)")
    total_label = "সম্ভাব্য মোট খরচ (উদাহরণ)" if bn else "Illustrative total cost"
    equation = "মোট = যাতায়াতের সংখ্যা × (যাতায়াতের খরচ + আয়হানি) + অন্যান্য খরচ" if bn else "Total = visits × (transport + lost income) + other costs"
    def fmt(v):
        st = f"{v:,}"
        return st.translate(DIGITS) if bn else st
    controls = "".join(f'<label><span>{label}</span><output data-burden-out="{k}">{fmt(v)}</output>'
                       f'<input type="number" data-burden="{k}" min="0" step="1" value="{v}"></label>'
                       for k, label, v in zip(keys, labels, values))
    amounts = (visits*fare, visits*income, fees)
    total = sum(amounts)
    names = ("যাতায়াত", "আয়হানি", "অন্যান্য") if bn else ("Transport", "Lost income", "Other")
    bars = "".join(f'<div class="ev-barrow"><div class="ev-label"><span>{label}</span>'
                   f'<strong data-burden-amount="{k}">৳{fmt(v)}</strong></div><div class="ev-track" aria-hidden="true">'
                   f'<div class="ev-bar" data-burden-bar="{k}" style="width:{100*v/total if total else 0:.6f}%"></div></div></div>'
                   for k, label, v in zip(("travel", "lost", "other"), names, amounts))
    fallback = (f"উদাহরণ: {fmt(visits)} × ({fmt(fare)} + {fmt(income)}) + {fmt(fees)} টাকা।" if bn else
                f"Example: {fmt(visits)} × ({fmt(fare)} + {fmt(income)}) + {fmt(fees)} taka.")
    markup = (f'<figure class="editorial-visual ev-science ev-compact" data-editorial-visual="calculator" data-ev-calculator="burden" lang="{lang}">'
              f'<strong class="ev-title">{title}</strong><div class="ev-equation">{equation}</div>'
              f'<div class="ev-controls" hidden>{controls}</div><noscript><p>{fallback}</p></noscript>'
              f'<div class="ev-stat" aria-live="polite"><span>{total_label}</span><strong data-burden-total>৳{fmt(total)}</strong></div>'
              f'{bars}<figcaption>{caption}</figcaption></figure>')
    return markup, ("burden", tuple(values))


def expand_visuals(source, lang):
    """Expand top-level backtick fences, leaving ordinary code and legacy HTML intact."""
    lines = source.splitlines(keepends=True)
    output, signatures = [], []
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.rstrip() == "```ebr-visual":
            start = i
            i += 1
            while i < len(lines) and lines[i].rstrip() != "```":
                i += 1
            if i == len(lines):
                raise ValueError(f"unclosed ebr-visual block at line {start+1}")
            try:
                markup, signature = figure(json.loads("".join(lines[start+1:i])), lang)
            except (ValueError, TypeError, OverflowError) as exc:
                raise ValueError(f"ebr-visual at line {start+1}: {exc}") from exc
            output.append("\n" + markup + "\n\n")
            signatures.append(signature)
        else:
            output.append(line)
            # Leave examples inside ordinary fenced code literal.
            match = re.match(r"^(`{3,}|~{3,})", line)
            if match:
                fence = match[1]
                while i+1 < len(lines):
                    i += 1
                    output.append(lines[i])
                    if re.fullmatch(re.escape(fence[0]) + "{" + str(len(fence)) + ",}\\s*", lines[i]):
                        break
        i += 1
    return "".join(output), signatures
