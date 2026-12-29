# Sauce Demo login tests

Three independent checks for the public practice shop at https://www.saucedemo.com/. The password is the demo value displayed on that page. No personal credentials are needed.

## Run locally

Use Python 3.11 or 3.12 with internet access. Open a terminal in the folder containing this README.

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium
.\.venv\Scripts\python.exe test_login.py
```

### macOS or Linux

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m playwright install chromium
.venv/bin/python test_login.py
```

On a minimal Ubuntu installation, use `.venv/bin/python -m playwright install --with-deps chromium` for the browser installation step. Installing system dependencies may require administrator access.

## What counts as a pass

1. **standard_user** reaches inventory.html and sees Products and at least one item.
2. **locked_out_user** stays on the login page and sees "Epic sadface: Sorry, this user has been locked out."
3. **standard_user with a wrong password** stays on the login page and sees "Epic sadface: Username and password do not match any user in this service".

Both rejection checks also verify that the login button is visible and no inventory list is present. Each case starts in a new browser context. Tests run one at a time and allow only requests to the practice shop. No responses are mocked.

A successful run ends with `Ran 3 tests` and `OK`. A failure returns a nonzero exit code. Run the last command again to repeat. For a certificate or connection error, verify that the site opens in your browser and check the network configuration.

Optional environment variables are CHROMIUM_PATH for an existing Chromium executable and HTTPS_PROXY for a network proxy. Leave them unset for the default Playwright installation.
