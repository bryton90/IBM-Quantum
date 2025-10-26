import os
from qiskit_ibm_runtime import QiskitRuntimeService

# ⚠️ ENTER YOUR IBM QUANTUM TOKEN HERE ⚠️
# Replace API_TOKEN xxxxxxxxxxxx with your actual token
IBM_TOKEN = "API_TOKEN xxxxxxxxxxxx"

# Verify token is configured
if "API_TOKEN xxxxxxxxxxxx" in IBM_TOKEN:
    print("❌ ERROR: Please replace API_TOKEN xxxxxxxxxxxx with your actual IBM Quantum API token")
    print("   Get it from: https://quantum.ibm.com/account")
    print("   Your token should look like: peNwV90_Iz4bgWd-LYsgjv93UnYzXAFb6FAQ1LXfXRik")
    raise ValueError("IBM Quantum token not configured")
elif len(IBM_TOKEN) < 30:
    print("❌ ERROR: Token appears too short.")
    print(f"   Current length: {len(IBM_TOKEN)} characters (should be 40-50)")
    raise ValueError("IBM Quantum token invalid")
else:
    print(f"✓ IBM Quantum token configured successfully!")
    print(f"  Token length: {len(IBM_TOKEN)} characters")
    os.environ['IBM_QUANTUM_TOKEN'] = IBM_TOKEN

# Save and load the IBM Quantum account
try:
    # Save the account credentials (this is the modern way)
    QiskitRuntimeService.save_account(token=IBM_TOKEN, overwrite=True)
    print("✅ Account credentials saved successfully!")
    
    # Initialize the service
    service = QiskitRuntimeService()
    print("✅ IBM Quantum Runtime service loaded successfully!")
    
    # List available backends
    print("\n📡 Available quantum backends:")
    backends = service.backends()
    for backend in backends:
        status = backend.status()
        print(f"  • {backend.name}")
        print(f"    - Status: {'🟢 Operational' if status.operational else '🔴 Down'}")
        print(f"    - Pending jobs: {status.pending_jobs}")
        
except Exception as e:
    print(f"❌ Error: {e}")
    print("\n Troubleshooting tips:")
    print("   1. Check your internet connection")
    print("   2. Verify your token is correct at https://quantum.ibm.com/account")
    print("   3. Make sure you have access to IBM Quantum services")
    print("   4. Try running: pip install --upgrade qiskit-ibm-runtime")
