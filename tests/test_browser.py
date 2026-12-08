"""Drive the installed browser page through its visible controls."""
import subprocess
import tempfile
import unittest
from pathlib import Path

FIXTURE = '<!doctype html>\n<meta charset="utf-8">\n<output>WAIT</output><iframe></iframe>\n<script>\nconst frame = document.querySelector("iframe");\nconst output = document.querySelector("output");\nfunction equal(actual, expected) {\n    if (JSON.stringify(actual) !== JSON.stringify(expected)) {\n        throw new Error(JSON.stringify({actual, expected}));\n    }\n}\nframe.onload = async () => {\n    try {\n        const doc = frame.contentDocument;\n        const el = (id) => doc.getElementById(id);\n        const click = (id) => el(id).click();\n        const change = (id, value) => {\n            el(id).value = value;\n            el(id).dispatchEvent(new Event("change", {bubbles: true}));\n        };\n        equal(el("courier-field").hidden, false);\nequal(el("pickup-field").hidden, true);\nclick("submit");\nequal(el("address").validity.valueMissing, true);\nequal(el("result").textContent, "");\nchange("mode", "pickup");\nequal(el("address").disabled, true);\nequal(el("pickup-field").hidden, false);\nclick("submit");\nequal(el("point").validity.valueMissing, true);\nequal(el("result").textContent, "");\nchange("point", "north");\nclick("submit");\nequal(JSON.parse(el("result").textContent), {mode: "pickup", pickup_point: "north"});\nchange("mode", "courier");\nchange("address", "4 Green Street");\nclick("submit");\nequal(JSON.parse(el("result").textContent), {mode: "courier", address: "4 Green Street"});\n        output.textContent = "PASS";\n    } catch (error) {\n        output.textContent = "FAIL " + error;\n    }\n};\nframe.src = "__APP__";\n</script>'


class BrowserTests(unittest.TestCase):
    """Check user-visible browser outcomes on the actual page."""

    def test_controls(self):
        """Open the page in Chrome and execute the live interaction scenario."""
        app = Path(__file__).resolve().parents[1] / "index.html"
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work)
            harness = folder / "harness.html"
            harness.write_text(FIXTURE.replace("__APP__", app.as_uri()), encoding="utf-8")
            result = subprocess.run(
                ["google-chrome", "--headless", "--disable-background-networking",
                 "--allow-file-access-from-files", f"--user-data-dir={folder / 'chrome'}",
                 "--virtual-time-budget=5000", "--dump-dom", harness.as_uri()],
                timeout=18, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            actual = result.stdout.split("<output>", 1)[-1].split("</output>", 1)[0]
            self.assertEqual(actual, "PASS")


if __name__ == "__main__":
    unittest.main()
