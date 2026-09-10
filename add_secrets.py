import os
import requests
from base64 import b64encode
from nacl import encoding, public

GITHUB_TOKEN = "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"
REPO = "amitkr26/GATE-2027"

def encrypt(public_key: str, secret_value: str) -> str:
    public_key = public.PublicKey(public_key.encode("utf-8"), encoding.Base64Encoder())
    sealed_box = public.SealedBox(public_key)
    encrypted = sealed_box.encrypt(secret_value.encode("utf-8"))
    return b64encode(encrypted).decode("utf-8")

def add_secret(secret_name, secret_value):
    headers = {
        "Authorization": f"token {GITHUB_TOKEN}",
        "Accept": "application/vnd.github.v3+json"
    }
    
    # 1. Get the public key
    r = requests.get(f"https://api.github.com/repos/{REPO}/actions/secrets/public-key", headers=headers)
    r.raise_for_status()
    key_data = r.json()
    key = key_data["key"]
    key_id = key_data["key_id"]
    
    # 2. Encrypt the secret
    encrypted_value = encrypt(key, secret_value)
    
    # 3. Upload the secret
    data = {
        "encrypted_value": encrypted_value,
        "key_id": key_id
    }
    r = requests.put(f"https://api.github.com/repos/{REPO}/actions/secrets/{secret_name}", headers=headers, json=data)
    r.raise_for_status()
    print(f"Secret {secret_name} added/updated successfully.")

if __name__ == "__main__":
    add_secret("VERCEL_TOKEN", "vcp_6ktNuYWL7loBJqxTJQl4pFrZ6Rz4aAwCYHNVzY40sKnFVwZrcH0TVqqh")
    add_secret("VERCEL_ORG_ID", "team_pQehCNi1d81iBTUMLa1Wzzfx")
    add_secret("VERCEL_PROJECT_ID", "prj_7GDTtAHcGY44c1mCo2sUVjNdEmbb")
