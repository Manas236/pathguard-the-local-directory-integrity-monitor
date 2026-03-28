import os
import hashlib
import json
from pathlib import Path
from typing import Dict, Set, Tuple

class IntegrityScanner:
    def __init__(self, root_path: str, manifest_path: str = ".pathguard.json"):
        self.root_path = Path(root_path).resolve()
        self.manifest_path = self.root_path / manifest_path
        self.block_size = 65536

    def _calculate_hash(self, file_path: Path) -> str:
        sha256 = hashlib.sha256()
        try:
            with open(file_path, 'rb') as f:
                while chunk := f.read(self.block_size):
                    sha256.update(chunk)
            return sha256.hexdigest()
        except (PermissionError, OSError):
            return "ACCESS_DENIED"

    def generate_manifest(self) -> Dict[str, str]:
        manifest = {}
        for root, _, files in os.walk(self.root_path):
            for name in files:
                full_path = Path(root) / name
                if full_path == self.manifest_path:
                    continue
                relative_path = str(full_path.relative_to(self.root_path))
                manifest[relative_path] = self._calculate_hash(full_path)
        
        with open(self.manifest_path, 'w') as f:
            json.dump(manifest, f, indent=4)
        return manifest

    def load_manifest(self) -> Dict[str, str]:
        if not self.manifest_path.exists():
            raise FileNotFoundError("Manifest not found. Run 'init' first.")
        with open(self.manifest_path, 'r') as f:
            return json.load(f)

    def scan(self) -> Tuple[Set[str], Set[str], Set[str]]:
        old_manifest = self.load_manifest()
        current_manifest = {}
        
        for root, _, files in os.walk(self.root_path):
            for name in files:
                full_path = Path(root) / name
                if full_path == self.manifest_path:
                    continue
                relative_path = str(full_path.relative_to(self.root_path))
                current_manifest[relative_path] = self._calculate_hash(full_path)

        old_files = set(old_manifest.keys())
        current_files = set(current_manifest.keys())

        added = current_files - old_files
        deleted = old_files - current_files
        modified = {
            f for f in (current_files & old_files)
            if current_manifest[f] != old_manifest[f]
        }

        return added, deleted, modified