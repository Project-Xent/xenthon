import os

import xenthon as xt

DEFAULT = 1


def _path():
    base = os.environ.get("LOCALAPPDATA")
    return os.path.join(base, "fluxent-gallery.ini") if base else None


def load():
    path = _path()
    try:
        with open(path, "rb") as f:
            data = f.read(64).decode("ascii", "ignore")
    except (OSError, TypeError):
        return DEFAULT
    if not data.startswith("backdrop="):
        return DEFAULT
    try:
        value = int(data[len("backdrop="):].strip())
    except ValueError:
        return DEFAULT
    return value if 0 <= value <= 3 else DEFAULT


def apply(index):
    xt.set_backdrop(index)
    path = _path()
    if path:
        with open(path, "w", newline="") as f:
            f.write(f"backdrop={index}\n")
