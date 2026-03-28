import hashlib
import os
from pathlib import Path

def calculate_file_hash(file_path: Path, chunk_size: int = 65536) -> str:
    """
    Calculate the SHA-256 hash of a file.
    
    Args:
        file_path: Path object to the file.
        chunk_size: Size of the data chunk to read (default 64KB).
        
    Returns:
        The hexadecimal SHA-256 hash string.
    """
    sha256 = hashlib.sha256()
    try:
        with open(file_path, "rb") as f:
            while chunk := f.read(chunk_size):
                sha256.update(chunk)
        return sha256.hexdigest()
    except (IOError, PermissionError):
        return ""

def get_directory_state(root_path: Path) -> dict:
    """
    Scan a directory and generate a mapping of relative file paths to their SHA-256 hashes.
    
    Args:
        root_path: The directory to scan.
        
    Returns:
        A dictionary where keys are relative file paths as strings and values are hash strings.
    """
    state = {}
    root = Path(root_path).resolve()
    
    for dirpath, _, filenames in os.walk(root):
        for filename in filenames:
            full_path = Path(dirpath) / filename
            
            # Skip the manifest file itself if it resides within the target directory
            if full_path.name == ".pathguard_manifest":
                continue
                
            relative_path = str(full_path.relative_to(root))
            file_hash = calculate_file_hash(full_path)
            
            if file_hash:
                state[relative_path] = file_hash
                
    return state

def verify_integrity(stored_state: dict, current_state: dict):
    """
    Compare two states and identify changes.
    
    Args:
        stored_state: The baseline dictionary from the manifest.
        current_state: The dictionary representing the current directory state.
        
    Returns:
        A tuple of sets: (modified, added, deleted)
    """
    stored_keys = set(stored_state.keys())
    current_keys = set(current_state.keys())
    
    added = current_keys - stored_keys
    deleted = stored_keys - current_keys
    
    modified = {
        path for path in (stored_keys & current_keys)
        if stored_state[path] != current_state[path]
    }
    
    return modified, added, deleted