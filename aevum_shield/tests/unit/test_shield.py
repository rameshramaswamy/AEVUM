import pytest
from unittest.mock import MagicMock
from src.shield.vault.manager import ShieldVault

def test_vault_secret_retrieval():
    # Mock GCP Secret Client
    mock_client = MagicMock()
    vault = ShieldVault(project_id="test-project")
    vault.secret_client = mock_client
    
    # Simulate GCP response
    mock_client.access_secret_version.return_value.payload.data = b"my-super-secret"
    
    secret = vault.get_secret("DB_PASSWORD")
    assert secret == "my-super-secret"
    mock_client.access_secret_version.assert_called_once()