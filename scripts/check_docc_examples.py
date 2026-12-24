#!/usr/bin/env python3
"""Compile a DocC extension and verify its symbol abstract and parameter content."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parent.parent
FIXTURE = ROOT / "tests/docc"


def run(command: list[str]) -> None:
    result = subprocess.run(command, capture_output=True, text=True, timeout=60)
    if result.returncode:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(f"Command failed: {' '.join(command)}\n{details[-4000:]}")


def text_content(value) -> str:
    if isinstance(value, dict):
        if value.get("type") == "text":
            return value.get("text", "")
        return "".join(text_content(child) for child in value.values())
    if isinstance(value, list):
        return "".join(text_content(child) for child in value)
    return ""


def main() -> None:
    if sys.platform != "darwin":
        raise RuntimeError("The DocC fixture requires macOS and Xcode command-line tools.")
    lines = (FIXTURE / "OrdersClient.docc/Submit.md").read_text().splitlines()
    if not lines or not lines[0].startswith("# ``") or not lines[0].endswith("``"):
        raise RuntimeError("The fixture must start with a DocC symbol heading.")
    symbol = lines[0].removeprefix("# ``").removesuffix("``")
    summaries = [line.strip() for line in lines[1:] if line.strip()]
    if not summaries:
        raise RuntimeError("The fixture must supply a single-line method abstract.")
    expected_abstract = summaries[0]
    parameter_prefix = "- Parameter orderID: "
    descriptions = [line.removeprefix(parameter_prefix) for line in lines
                    if line.startswith(parameter_prefix)]
    if len(descriptions) != 1 or not descriptions[0].strip():
        raise RuntimeError("The fixture must supply one nonempty single-line orderID parameter description.")
    expected_parameter = descriptions[0].strip()

    with tempfile.TemporaryDirectory(prefix="swift-comments-docc-") as temporary:
        scratch = Path(temporary)
        symbols = scratch / "symbols"
        symbols.mkdir()
        output = scratch / "site"
        run([
            "swiftc", "-emit-module", "-emit-symbol-graph", "-warnings-as-errors",
            "-emit-symbol-graph-dir", str(symbols), "-module-name", "DocCExampleContracts",
            "-parse-as-library", "-emit-module-path", str(scratch / "DocCExampleContracts.swiftmodule"),
            "-module-cache-path", str(scratch / "ModuleCache"), str(FIXTURE / "OrdersClient.swift"),
        ])
        run([
            "xcrun", "docc", "convert", str(FIXTURE / "OrdersClient.docc"),
            "--additional-symbol-graph-dir", str(symbols), "--output-path", str(output),
            "--fallback-display-name", "DocCExampleContracts", "--fallback-bundle-identifier",
            "example.DocCExampleContracts", "--fallback-bundle-version", "1.0",
            "--warnings-as-errors", "--diagnostic-level", "warning",
        ])
        pages = [json.loads(path.read_text()) for path in (output / "data").rglob("*.json")]
        methods = [page for page in pages if page.get("kind") == "symbol"
                   and page.get("metadata", {}).get("title") == symbol.split("/")[-1]]
        if len(methods) != 1:
            raise RuntimeError(f"Expected one resolved method page for {symbol}, found {len(methods)}.")
        page = methods[0]
        if text_content(page.get("abstract", [])) != expected_abstract:
            raise RuntimeError("The method abstract did not come from the documentation extension.")
        parameters = [parameter for section in page.get("primaryContentSections", [])
                      if section.get("kind") == "parameters"
                      for parameter in section.get("parameters", []) if parameter.get("name") == "orderID"]
        if len(parameters) != 1 or text_content(parameters[0].get("content", [])) != expected_parameter:
            raise RuntimeError("The method's orderID parameter did not receive the external documentation.")
    print("PASS: DocC extension supplies the resolved method abstract and orderID parameter")


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, OSError, subprocess.TimeoutExpired, ValueError, StopIteration) as error:
        print(f"DocC validation failed: {error}", file=sys.stderr)
        sys.exit(1)
