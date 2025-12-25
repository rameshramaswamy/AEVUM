from typing import Dict, Any

# Clinical Reference Ranges (Source: Standard Lab References / Longevity Protocols)
# In production, this can be loaded from a JSON file or a Postgres table.
CLINICAL_RANGES: Dict[str, Dict[str, Any]] = {
    "ApoB": {
        "unit": "mg/dL",
        "optimal": (0, 60),
        "standard": (60, 90),
        "high": (90, 120),
        "critical": (120, float('inf'))
    },
    "HbA1c": {
        "unit": "%",
        "optimal": (4.0, 5.2),
        "standard": (5.2, 5.6),
        "pre_diabetic": (5.7, 6.4),
        "diabetic": (6.5, float('inf'))
    },
    "Vitamin D": {
        "unit": "ng/mL",
        "low": (0, 30),
        "standard": (30, 50),
        "optimal": (50, 80),
        "high": (80, float('inf'))
    }
}