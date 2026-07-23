from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend

def hash_sha256(data):
    digest = hashes.Hash(hashes.SHA256(), backend=default_backend())
    digest.update(data)
    hashed_data = digest.finalize()
    return hashed_data
