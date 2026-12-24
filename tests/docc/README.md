# DocC Fixture

Run `python3 scripts/check_docc_examples.py` on macOS with Xcode command-line tools.

The fixture stands in for a generated client; no generator or service is involved.
Its Swift declarations have no source documentation. The DocC extension supplies
the method abstract and `orderID` parameter description, which the check verifies
in the resolved symbol page. The fixture keeps both descriptions on single lines
of plain text. An empty parameter description fails validation.

Compiler and DocC warnings fail the check. Module outputs, symbol graphs, and the
compiled site use a temporary directory that is removed after execution.
This verifies compilation, symbol resolution, and applied documentation content;
it does not inspect the visual rendering in a browser or Quick Help.
