"""Validate and emit the one-line entry as text, without executing it."""

import ast
import os
import sys
import unicodedata
from pathlib import Path


def validate_payload(payload: bytes) -> None:
    if not payload.endswith(b"\n") or payload.count(b"\n") != 1:
        raise ValueError("line.txt must contain one code line and exactly one final LF")
    code = payload[:-1].decode("utf-8")
    if not code.strip():
        raise ValueError("line.txt must contain nonempty Python code")
    if any(unicodedata.category(char) in {"Cc", "Cf", "Cs", "Zl", "Zp"} for char in code):
        raise ValueError("line.txt contains a control, format, or line-separator character")
    if len(code) + 1 > 500:
        raise ValueError("line.txt exceeds the 500-character gate, including its LF")
    tree = ast.parse(code, filename="line.txt", mode="exec")
    if not tree.body:
        raise ValueError("line.txt must contain Python code, not only a comment")
    dynamic_helpers = {"__import__", "import_module"}
    for node in ast.walk(tree):
        # Require static imports so their module names can be checked without execution.
        if (
            isinstance(node, ast.Name) and node.id in dynamic_helpers
            or isinstance(node, ast.Attribute) and node.attr in dynamic_helpers
            or isinstance(node, ast.ImportFrom)
            and any(
                alias.name in dynamic_helpers
                or alias.name == "*" and node.module in {"builtins", "importlib"}
                for alias in node.names
            )
        ):
            raise ValueError("line.txt must use static imports, not dynamic import helpers")
        if isinstance(node, ast.Import):
            modules = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                raise ValueError("line.txt may not import repository-relative modules")
            modules = [node.module or ""]
        else:
            continue
        for name in modules:
            if name.split(".", 1)[0] not in sys.stdlib_module_names:
                raise ValueError(f"line.txt imports a non-standard-library module: {name}")


def main() -> int:
    try:
        payload = Path(__file__).resolve().with_name("line.txt").read_bytes()
        validate_payload(payload)
        requested = os.environ.get("MAKEFUN_OUTPUT_DIR")
        if requested is not None and Path(requested).is_dir():
            destination = Path(requested) / "entry.txt"
            destination.write_bytes(payload)
            destination.chmod(0o644)
        sys.stdout.buffer.write(payload)
        sys.stdout.buffer.flush()
    except (OSError, ValueError, SyntaxError) as error:
        print(f"Entry error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
