from enum import Enum
from typing import List, Dict, Any

class RoleClearance(Enum):
    FIELD_OFFICER = 1
    INVESTIGATOR = 2
    TRIBUNAL_JUDGE = 3
    SYSTEM_ADMIN = 4

class SensitivityLevel(Enum):
    PUBLIC = 1
    INTERNAL = 2
    CONFIDENTIAL_PII = 3
    CRITICAL_RESTRICTED = 4

def check_clearance(user_role: str, data_sensitivity: SensitivityLevel) -> bool:
    """
    Validates if a user role has the required clearance to view specific data.
    """
    role_map = {
        "FIELD_OFFICER": RoleClearance.FIELD_OFFICER,
        "INVESTIGATOR": RoleClearance.INVESTIGATOR,
        "TRIBUNAL_JUDGE": RoleClearance.TRIBUNAL_JUDGE,
        "SYSTEM_ADMIN": RoleClearance.SYSTEM_ADMIN
    }
    
    current_clearance = role_map.get(user_role.upper(), RoleClearance.FIELD_OFFICER)
    
    # Simple hierarchy check: User clearance must be >= Data sensitivity
    return current_clearance.value >= data_sensitivity.value

def filter_payload_by_rbac(payload: Dict[str, Any], user_role: str) -> Dict[str, Any]:
    """
    Scans a dictionary payload and removes keys that exceed the user's clearance.
    (This works in tandem with PII masking for text fields).
    """
    # Example hardcoded mapping, in production this would be pulled from OKF/Catalyst
    field_sensitivity = {
        "case_id": SensitivityLevel.PUBLIC,
        "fir_number": SensitivityLevel.PUBLIC,
        "summary": SensitivityLevel.INTERNAL,
        "victim_name": SensitivityLevel.CONFIDENTIAL_PII,
        "informant_details": SensitivityLevel.CRITICAL_RESTRICTED,
        "threat_score": SensitivityLevel.INTERNAL,
        "c2_server_ip": SensitivityLevel.CONFIDENTIAL_PII
    }
    
    sanitized = {}
    for key, value in payload.items():
        sensitivity = field_sensitivity.get(key, SensitivityLevel.CONFIDENTIAL_PII) # Default to secure
        if check_clearance(user_role, sensitivity):
            sanitized[key] = value
        else:
            sanitized[key] = "[REDACTED_DUE_TO_CLEARANCE]"
            
    return sanitized
