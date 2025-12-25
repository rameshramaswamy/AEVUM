from google.auth import default
from google.cloud import kms
from cryptography.fernet import Fernet
import base64
from cachetools import TTLCache, cached
from google.cloud import secretmanager_v1

class ShieldVault:
    def __init__(self, project_id: str):
        self.project_id = project_id
        self.client = secretmanager_v1.SecretManagerServiceAsyncClient()
        # Secrets expire from local cache every 5 minutes to force rotation check
        self.ttl_cache = TTLCache(maxsize=100, ttl=300)

    async def get_secret(self, secret_id: str, version: str = "latest") -> str:
        """Retrieves a secret with version-awareness and TTL caching."""
        cache_key = f"{secret_id}:{version}"
        if cache_key in self.ttl_cache:
            return self.ttl_cache[cache_key]

        name = f"projects/{self.project_id}/secrets/{secret_id}/versions/{version}"
        response = await self.client.access_secret_version(request={"name": name})
        secret_val = response.payload.data.decode("UTF-8")
        
        self.ttl_cache[cache_key] = secret_val
        return secret_val

    def encrypt_data(self, key_id: str, plaintext: str) -> str:
        """Encrypts sensitive data (PII/Health) using GCP KMS."""
        parent = f"projects/{self.project_id}/locations/global/keyRings/aevum-ring/cryptoKeys/{key_id}"
        response = self.kms_client.encrypt(request={'name': parent, 'plaintext': plaintext.encode()})
        return base64.b64encode(response.ciphertext).decode('utf-8')

    def decrypt_data(self, key_id: str, ciphertext_b64: str) -> str:
        """Decrypts data using GCP KMS."""
        parent = f"projects/{self.project_id}/locations/global/keyRings/aevum-ring/cryptoKeys/{key_id}"
        ciphertext = base64.b64decode(ciphertext_b64)
        response = self.kms_client.decrypt(request={'name': parent, 'ciphertext': ciphertext})
        return response.plaintext.decode('utf-8')
    
class ShieldVault(ShieldVault): 
    async def get_encryption_key(self, key_id: str) -> Fernet:
        """
        Generates a symmetric key wrapped by GCP KMS.
        Provides a second layer of encryption for specific database fields.
        """
        # Fetch the 'Master' wrapping key from KMS
        raw_key = await self.get_secret(key_id)
        return Fernet(base64.urlsafe_b64encode(raw_key.encode()[:32]))

    async def encrypt_field(self, plaintext: str, fernet: Fernet) -> str:
        return fernet.encrypt(plaintext.encode()).decode()

    async def decrypt_field(self, ciphertext: str, fernet: Fernet) -> str:
        return fernet.decrypt(ciphertext.encode()).decode()