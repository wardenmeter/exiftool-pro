# ExifTool (v2.4.7) — Portable Workspace Helper (build 311884b5)
import json
import os
import platform

APP_METADATA = {
    "name": "ExifTool",
    "version": "v2.4.7",
    "build_id": "311884b5",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
