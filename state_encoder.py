"""
State encoding for URL query param (LZ-String).
Node.js only implementation.
"""
import json
import os
import subprocess
from typing import Optional


class StateEncoder:
    """Encodes state dict for URL query param using Node.js script."""

    def __init__(self, node_encode_dir: Optional[str] = None):
        if node_encode_dir is not None:
            self._script_dir = node_encode_dir
        else:
            base_dir = os.path.dirname(os.path.abspath(__file__))
            self._script_dir = os.path.join(base_dir, "node_encode")

    def encode(self, state: dict) -> str:
        """Return URL-safe encoded state string."""
        state_json = json.dumps(state, separators=(",", ":"))
        js_path = os.path.join(self._script_dir, "encode_state.js")
        node_modules = os.path.join(self._script_dir, "node_modules")

        if not os.path.isfile(js_path):
            raise RuntimeError(f"Missing encoder script: {js_path}")
        if not os.path.isdir(node_modules):
            raise RuntimeError(
                f"Missing node_modules in {self._script_dir}. Run: cd node_encode && npm install"
            )

        try:
            result = subprocess.run(
                ["node", js_path],
                input=state_json,
                capture_output=True,
                text=True,
                timeout=5,
                cwd=self._script_dir,
            )
        except (FileNotFoundError, subprocess.TimeoutExpired, OSError) as exc:
            raise RuntimeError("Node.js encoder execution failed.") from exc

        if result.returncode != 0:
            stderr = (result.stderr or "").strip()
            raise RuntimeError(f"Node.js encoder returned error: {stderr or 'unknown error'}")

        encoded = (result.stdout or "").strip()
        if not encoded:
            raise RuntimeError("Node.js encoder returned empty output.")

        return encoded
