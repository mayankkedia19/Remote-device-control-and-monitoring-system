import json
import hmac
import hashlib

SECRET_KEY = b'secret123'

def create_message(data):
    return json.dumps(data).encode()

def parse_message(message):
    return json.loads(message.decode())

def generate_hmac(message):
    return hmac.new(SECRET_KEY, message, hashlib.sha256).hexdigest()

def verify_hmac(message, received_hmac):
    calculated = generate_hmac(message)
    return hmac.compare_digest(calculated, received_hmac)