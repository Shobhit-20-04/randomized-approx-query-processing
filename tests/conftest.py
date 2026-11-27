import os
import sys

# Ensure project root and src are in sys.path
root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
for p in [root_dir, os.path.join(root_dir, "src")]:
    if p not in sys.path:
        sys.path.insert(0, p)
