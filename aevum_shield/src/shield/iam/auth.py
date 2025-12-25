from keycloak import KeycloakOpenID
from fastapi import HTTPException, Security, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt

class ShieldAuth:
    def __init__(self, server_url, realm, client_id, client_secret):
        self.keycloak_openid = KeycloakOpenID(
            server_url=server_url,
            realm_name=realm,
            client_id=client_id,
            client_secret_key=client_secret
        )
        self.security = HTTPBearer()

    async def verify_token(self, auth: HTTPAuthorizationCredentials = Security(HTTPBearer())):
        """Enterprise-grade token validation against Keycloak."""
        try:
            token = auth.credentials
            # Decode and validate with Keycloak public key
            KEYCLOAK_PUBLIC_KEY = "-----BEGIN PUBLIC KEY-----\n" + self.keycloak_openid.public_key() + "\n-----END PUBLIC KEY-----"
            options = {"verify_signature": True, "verify_aud": True, "exp": True}
            
            token_info = self.keycloak_openid.decode_token(token, key=KEYCLOAK_PUBLIC_KEY, options=options)
            return token_info
        except Exception as e:
            raise HTTPException(status_code=401, detail=f"Invalid or expired token: {str(e)}")
        
class FastAuth(ShieldAuth):
    _public_keys = None

    async def get_jwks(self):
        """Fetch and cache Keycloak Public Keys for local validation."""
        if not self._public_keys:
            # logic to fetch keys from {keycloak_url}/realms/{realm}/protocol/openid-connect/certs
            pass
        return self._public_keys

    async def authenticate_fast(self, token: str):
        """Validates token locally without a network call to Keycloak."""
        keys = await self.get_jwks()
        # Local validation using python-jose
        return jwt.decode(token, keys, algorithms=['RS256'], audience='aevum-api')