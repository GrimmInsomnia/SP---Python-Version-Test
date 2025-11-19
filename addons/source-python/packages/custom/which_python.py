# which_python.py
import sys, platform, struct

print("\n[PYTHON DIAGNOSTIC OUTPUT]")
print("--------------------------------------------------")
print("Executable :", sys.executable)
print("Version    :", platform.python_version())
print("Architecture:", "64-bit" if struct.calcsize("P") * 8 == 64 else "32-bit")
print("\nSYS.PATH:")
for p in sys.path:
    print("  ", p)
print("--------------------------------------------------\n")
