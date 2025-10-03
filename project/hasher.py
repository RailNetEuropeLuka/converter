import hashlib

def sha1_encrypt(input_string: str) -> str:
    """
    Compute the SHA-1 hex digest of the given input string.

    Args:
        input_string (str): The string to hash.

    Returns:
        str: The SHA-1 hash as a 40-character hex string.
    """
    sha1_hash = hashlib.sha1()
    sha1_hash.update(input_string.encode("utf-8"))
    return sha1_hash.hexdigest()


# Example usage (only runs if you execute this file directly)
if __name__ == "__main__":
    input_string = "MT12345/2024-01-01_2024-12-31/Track 1/2024-01-01_None/Platform 2/None_None"
    encrypted_string = sha1_encrypt(input_string)
    print("Original string:", input_string)
    print("SHA-1 encrypted string:", encrypted_string)