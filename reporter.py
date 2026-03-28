import hashlib
import os
import json
from pathlib import Path

def calculate_file_hash(file_path: Path, chunk_size: int = 65536) -> str:
    """Calculates the SHA-256 hash of a file."""
    sha256 = hashlib.sha256()
    try:
        with open(file_path, 'rb') as f:
            while chunk := f.read(chunk_size):
                sha256.update(chunk)
        return sha256.hexdigest()
    except (OSError, PermissionError):
        return None

def scan_directory(directory_path: Path) -> dict:
    """Scans the directory and returns a mapping of relative paths to hashes."""
    manifest = {}
    for root, _, files in os.walk(directory_path):
        for name in files:
            full_path = Path(root) / name
            relative_path = str(full_path.relative_to(directory_path))
            file_hash = calculate_file_hash(full_path)
            if file_hash:
                manifest[relative_path] = file_hash
    return manifest

def save_manifest(manifest: dict, manifest_path: Path):
    """Saves the manifest dictionary to a JSON file."""
    with open(manifest_path, 'w') as f:
        json.dump(manifest, f, indent=4)

def load_manifest(manifest_path: Path) -> dict:
    """Loads the manifest dictionary from a JSON file."""
    if not manifest_path.exists():
        return {}
    with open(manifest_path, 'r') as f:
        return json.load(f)

def compare_manifests(old_manifest: dict, new_manifest: dict):
    """Compares two manifests and returns added, deleted, and modified files."""
    added = set(new_manifest.keys()) - set(old_manifest.keys())
    deleted = set(old_manifest.keys()) - set(new_manifest.keys())
    modified = {
        path for path in (set(new_manifest.keys()) & set(old_manifest.keys()))
        if new_manifest[path] != old_manifest[path]
    }
    return added, deleted, modified