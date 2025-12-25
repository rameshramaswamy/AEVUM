from typing import List, Any
from src.nexus.models.uhs import HealthMetric
from src.nexus.normalization.mappers.dexcom import DexcomMapper
from src.nexus.normalization.mappers.apple import AppleHealthMapper # Integrated
from src.nexus.normalization.mappers.oura import OuraMapper

class NormalizationEngine:
    MAPPERS = {
        "dexcom": DexcomMapper,
        "apple_health": AppleHealthMapper, # Registered
        "oura": OuraMapper
    }

    @classmethod
    def normalize(cls, provider: str, user_id: str, raw_data: Any) -> List[HealthMetric]:
        mapper = cls.MAPPERS.get(provider)
        if not mapper:
            raise ValueError(f"Provider {provider} not supported.")
        
        # Maps raw provider JSON to Unified Health Schema (UHS)
        return mapper.map_to_uhs(user_id, raw_data)