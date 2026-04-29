import hashlib

def generate_hash(name, dob, id_number):
    data = f"{name}-{dob}-{id_number}"
    return hashlib.sha256(data.encode()).hexdigest()