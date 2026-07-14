import re
from typing import Tuple, List

# Basic regex patterns for PII detection
# In a full production environment, this is augmented with NER (Named Entity Recognition) from Catalyst QuickML
PHONE_REGEX = re.compile(r'\b(?:\+?91|0)?[6789]\d{9}\b')
EMAIL_REGEX = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b')
AADHAAR_REGEX = re.compile(r'\b\d{4}\s?\d{4}\s?\d{4}\b')

def mask_pii_in_text(text: str, user_role: str = "FIELD_OFFICER") -> Tuple[str, List[str]]:
    """
    Scans unstructured text and masks PII if the user lacks clearance.
    Returns the masked text and a redaction log.
    """
    from app.governance.rbac import check_clearance, SensitivityLevel
    
    # If user has Tribunal/Admin clearance, do not mask
    if check_clearance(user_role, SensitivityLevel.CONFIDENTIAL_PII):
        return text, []

    redaction_log = []
    original_text = text
    
    # Mask Phones
    if PHONE_REGEX.search(text):
        text = PHONE_REGEX.sub("[REDACTED_PHONE]", text)
        redaction_log.append("Masked phone number(s)")
        
    # Mask Emails
    if EMAIL_REGEX.search(text):
        text = EMAIL_REGEX.sub("[REDACTED_EMAIL]", text)
        redaction_log.append("Masked email address(es)")
        
    # Mask Aadhaar (Indian National ID)
    if AADHAAR_REGEX.search(text):
        text = AADHAAR_REGEX.sub("[REDACTED_GOVT_ID]", text)
        redaction_log.append("Masked government ID(s)")
        
    # NOTE: Masking names usually requires an NLP pipeline (e.g. spaCy or Catalyst QuickML API)
    # to find PROPN (Proper Nouns) representing people. 
    
    return text, redaction_log
