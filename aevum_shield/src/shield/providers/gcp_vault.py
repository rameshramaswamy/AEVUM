import logging
from google.cloud import secretmanager_v1
from google.api_core import retry, exceptions
from src.shield.core.interfaces import VaultInterface

logger = logging.getLogger(__name__)

class GCPVaultProvider(VaultInterface):
    def __init__(self, project_id: str):
        self.project_id = project_id
        self.client = secretmanager_v1.SecretManagerServiceAsyncClient()
        self._cache = {}

    async def get_secret(self, secret_id: str, version: str = "latest") -> str:
        """Fetch secret with exponential backoff and local caching."""
        if secret_id in self._cache:
            return self._cache[secret_id]

        name = f"projects/{self.project_id}/secrets/{secret_id}/versions/{version}"
        try:
            response = await self.client.access_secret_version(
                request={"name": name},
                retry=retry.AsyncRetry(initial=1.0, multiplier=2.0, maximum=10.0)
            )
            secret_value = response.payload.data.decode("UTF-8")
            self._cache[secret_id] = secret_value
            return secret_value
        except exceptions.GoogleAPICallError as e:
                logger.error(f"Failed to fetch secret {secret_id}: {str(e)}")
                raise RuntimeError("Vault connection error")