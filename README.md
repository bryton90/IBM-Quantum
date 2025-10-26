# IBM-Quantum

A small utility / setup script to validate and configure access to IBM Quantum services.  
This repository provides a quick way to verify your IBM Quantum API token, test connectivity, and list available backends before you run real quantum circuits.

## Features
- Validate IBM Quantum API token / credentials
- Save credentials for future use
- Test connectivity to IBM Quantum services
- List available backends, status, and queue lengths

## Requirements
- Python 3.8+
- Qiskit or the IBM Quantum provider (e.g., `qiskit-ibm-provider` or `qiskit` — whichever your script uses)
- Network access to IBM Quantum endpoints

Install dependencies (example):
```bash
pip install -r requirements.txt
```

## Quick start

1. Obtain your IBM Quantum API token (from your IBM Quantum account).
2. Set it for the script to use. You can either:
   - export an environment variable:
     ```bash
     export IBM_QUANTUM_API_TOKEN="<your-token-here>"
     ```
   - or follow the provider-specific method used by your script (for example, `ibm-quantum` account save utilities).

3. Run the setup/check script:
```bash
python scripts/setup_ibm_quantum.py
```
(Adjust the path/name above to match the actual script in this repo.)

## Example output
```
✔ Token validated
✔ Connected to IBM Quantum
Available backends:
- ibm_brisbane (online) — queue length: 3
- ibm_torino   (offline) — last update: 2025-xx-xx
```

## Usage details / flags
If your script supports options, document them here. Example:
```bash
python scripts/setup_ibm_quantum.py --save       # save credentials for future use
python scripts/setup_ibm_quantum.py --list       # list available backends
python scripts/setup_ibm_quantum.py --verbose    # show detailed connection/debug info
```

## Troubleshooting
- "Invalid token" — verify you copied the token correctly and ensure it hasn't expired or been revoked.
- "Network timeout" — check your network connection and any firewall/proxy settings.
- "No backends found" — check that your account has access to IBM Quantum backends or the provider package version is compatible.

## Next steps
Once this script works:
- Start developing quantum circuits with Qiskit and submit jobs to available backends.
- Add tests and CI to ensure the utility keeps working across environment changes.

## Contributing
Contributions welcome. Please open issues or PRs for improvements, bug fixes, or updates to supported providers.

## License
Specify the project license here (e.g., MIT). Add a LICENSE file to the repo if you haven't already.

## References
- IBM Quantum / Qiskit documentation — link to official docs for authentication and provider usage.
