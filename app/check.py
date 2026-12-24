"""Check every input before the app uses it. Bad input gets a clear message, never a crash."""


def validate(raw, fields):
    """raw = what the user sent (dict). Returns (clean dict, list of error messages)."""
    if not isinstance(raw, dict):
        return {}, ["send a JSON object"]
    clean, errs = {}, []
    for name, f in fields.items():
        if name not in raw or raw[name] in ("", None):
            errs.append(f"{name}: missing"); continue
        v = raw[name]
        try:
            if f["type"] == "int":
                v = int(v)
            elif f["type"] == "float":
                v = float(v)
            else:
                v = str(v).strip()
        except (TypeError, ValueError):
            errs.append(f"{name}: must be a {f['type']}"); continue
        if f["type"] in ("int", "float") and not (f["min"] <= v <= f["max"]):
            errs.append(f"{name}: must be between {f['min']} and {f['max']}"); continue
        if f["type"] == "choice" and v not in f["choices"]:
            errs.append(f"{name}: must be one of {', '.join(map(str, f['choices']))}"); continue
        if f["type"] == "str" and not (1 <= len(v) <= f.get("max_len", 200)):
            errs.append(f"{name}: 1 to {f.get('max_len', 200)} characters"); continue
        clean[name] = v
    extra = sorted(set(raw) - set(fields))
    if extra:
        errs.append(f"unknown field(s): {', '.join(extra)}")
    return clean, errs
