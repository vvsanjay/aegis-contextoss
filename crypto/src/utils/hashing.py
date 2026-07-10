import hashlib
import base58

def sha256_hash(data: str) -> str:
    """Compute SHA-256 hash of string data"""
    return hashlib.sha256(data.encode()).hexdigest()

def commitment_hash(data: str, salt: str) -> str:
    """Compute a commitment hash with salt"""
    combined = f"{data}:{salt}"
    return sha256_hash(combined)

def to_base58(hex_str: str) -> str:
    """Convert hex string to base58"""
    return base58.b58encode(bytes.fromhex(hex_str)).decode()
