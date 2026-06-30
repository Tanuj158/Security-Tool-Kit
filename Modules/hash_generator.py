'''import hashlib

def generate_hash(text):
    return hashlib.sha256(
        text.encode()
    ).hexdigest()'''

import hashlib

def generate_hash(text, hash_type):
    text = text.encode()

    if hash_type == "MD5":
        return hashlib.md5(text).hexdigest()

    elif hash_type == "SHA1":
        return hashlib.sha1(text).hexdigest()

    elif hash_type == "SHA224":
        return hashlib.sha224(text).hexdigest()

    elif hash_type == "SHA256":
        return hashlib.sha256(text).hexdigest()

    elif hash_type == "SHA384":
        return hashlib.sha384(text).hexdigest()

    elif hash_type == "SHA512":
        return hashlib.sha512(text).hexdigest()

    return "Invalid Hash Type"