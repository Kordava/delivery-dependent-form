# Delivery Request

A shop clerk can prepare a synthetic order for courier delivery or collection. The courier mode requires an address. The pickup mode accepts a pickup point and submits that field.

[Run and verify the demo](#run-and-verify-the-demo)

## Run and verify the demo

Verified in Google Chrome 158.0.8127.107 on Linux. Browser tests use CPython 3.12.3.

Open `index.html` in Chrome. The heading indicates the page is ready. Close its tab to stop. For the automated demo, start in the checkout root in Bash.

```bash
PROJECT="$(pwd)"
cd "$(mktemp -d)"
```

```bash
python3.12 "$PROJECT/tests/test_browser.py"
```

## Engineering decision

A field that is visually hidden can still take part in browser validation and submission. Switch visibility and the disabled state together so only the active field contributes to FormData.

Switch to Pickup, choose North counter and prepare the request. The payload contains the selected point.

See the [implementation](index.html) and the [regression tests](tests/test_browser.py).

## Run the tests

Run the full browser suite from the same temporary directory.

```bash
python3.12 -m unittest discover -s "$PROJECT/tests" -v
```
