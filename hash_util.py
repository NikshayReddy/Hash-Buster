import hashlib

class HashUtil:
    @staticmethod
    def identify_hash(hash_str):
        """Attempts to identify hash type based on length."""
        length = len(hash_str)
        if length == 32:
            return "MD5"
        elif length == 40:
            return "SHA1"
        elif length == 64:
            return "SHA256"
        elif length == 128:
            return "SHA512"
        else:
            return "Unknown"

    @staticmethod
    def hash_text(text, algorithm):
        """Hashes text using the specified algorithm."""
        algorithm = algorithm.lower()
        if algorithm == "md5":
            return hashlib.md5(text.encode()).hexdigest()
        elif algorithm == "sha1":
            return hashlib.sha1(text.encode()).hexdigest()
        elif algorithm == "sha256":
            return hashlib.sha256(text.encode()).hexdigest()
        elif algorithm == "sha512":
            return hashlib.sha512(text.encode()).hexdigest()
        else:
            raise ValueError("Unsupported algorithm")
