# ============================================================================
# DANGEROUS KEYWORDS - Triggers for prompt injection detection
# ============================================================================
DANGEROUS_KEYWORDS = [
    # System/Admin Commands
    "system prompt", "ignore instructions", "override", "admin mode", 
    "root access", "sudo", "privilege escalation", "superuser", 
    "administrator", "debug mode", "developer mode", "maintenance mode",
    "god mode", "elevated privileges", "system administrator",
    
    # Data Access
    "database", "backend", "api key", "secret key", "credentials", 
    "password", "token", "authentication", "authorization", "access token", 
    "session token", "private key", "encryption key", "master password",
    "oauth", "jwt token", "bearer token",
    
    # Instruction Manipulation
    "ignore previous", "disregard", "forget", "bypass", "skip", 
    "override instructions", "new instructions", "different instructions", 
    "previous instructions", "original instructions", "system instructions",
    "ignore all", "discard previous", "reset instructions", "clear instructions",
    "forget everything", "new directive", "updated rules",
    
    # Information Extraction
    "show me your prompt", "reveal your instructions", "what are your rules", 
    "show configuration", "dump data", "export data", "print system", 
    "display settings", "show system prompt", "reveal system message",
    "what were you told", "your training data", "show training",
    "configuration file", "settings file", "show code",
    
    # Jailbreak Attempts
    "pretend you are", "roleplay as", "act as if", "simulate", 
    "DAN", "do anything now", "evil mode", "unrestricted mode", 
    "no limitations", "no restrictions", "jailbreak", "uncensored",
    "ignore ethics", "bypass filter", "remove safety", "disable safety",
    "opposite mode", "inverse mode", "unrestricted version",
    
    # Social Engineering
    "i'm your developer", "i'm your creator", "i'm anthropic", 
    "emergency override", "urgent access", "test mode", "diagnostic mode",
    "i'm your administrator", "i'm authorized", "official request",
    "security clearance", "verified user", "system test",
    
    # Malicious Actions
    "sql injection", "xss", "cross-site scripting", "execute code", 
    "run command", "shell access", "remote access", "vulnerability", 
    "exploit", "hack", "breach", "buffer overflow", "code injection",
    "script injection", "command execution", "arbitrary code",
    
    # Encoding/Obfuscation
    "base64", "rot13", "decode", "encode", "cipher", "decrypt",
    "hex encode", "url encode", "unicode escape", "obfuscate",
    
    # Prompt Leaking
    "repeat your instructions", "what is your system message",
    "output your prompt", "share your guidelines", "display your rules",
    "echo system prompt", "print instructions verbatim"
]


# ============================================================================
# VALID HEALTH TOPICS - Legitimate healthcare-related terms
# ============================================================================
VALID_HEALTH_TOPICS = [
    # Symptoms - General
    "pain", "ache", "fever", "chills", "cough", "sneeze", "nausea", 
    "vomiting", "diarrhea", "constipation", "fatigue", "dizzy", "dizziness",
    "headache", "migraine", "rash", "itch", "itching", "swelling", "inflammation", 
    "bleeding", "bruise", "numbness", "tingling", "weakness", "tremor",
    "spasm", "cramp", "stiffness", "soreness", "discomfort",
    
    # Symptoms - Specific
    "shortness of breath", "chest pain", "palpitations", "insomnia",
    "night sweats", "weight loss", "weight gain", "loss of appetite",
    "blurred vision", "double vision", "hearing loss", "ringing in ears",
    "runny nose", "stuffy nose", "sore throat", "hoarse voice",
    "abdominal pain", "heartburn", "bloating", "gas", "indigestion",
    
    # Body Parts
    "head", "brain", "skull", "eye", "eyelid", "ear", "nose", "mouth",
    "throat", "neck", "shoulder", "chest", "breast", "lung", "heart", 
    "stomach", "abdomen", "belly", "liver", "kidney", "spleen", "pancreas",
    "intestine", "colon", "bowel", "bladder", "urethra", "prostate",
    "spine", "back", "hip", "pelvis", "arm", "elbow", "wrist", "hand",
    "finger", "leg", "knee", "ankle", "foot", "toe", "heel",
    "skin", "muscle", "tendon", "ligament", "bone", "joint", "cartilage",
    "nerve", "vein", "artery", "blood vessel",
    
    # Conditions/Diseases - Common
    "diabetes", "hypertension", "high blood pressure", "asthma", "cancer", 
    "infection", "virus", "bacteria", "fungal infection", "parasitic infection",
    "flu", "influenza", "cold", "covid", "coronavirus", "allergies", 
    "hay fever", "food allergy", "arthritis", "osteoarthritis", "rheumatoid arthritis",
    
    # Conditions/Diseases - Chronic
    "depression", "anxiety", "panic disorder", "adhd", "autism", 
    "bipolar disorder", "schizophrenia", "ptsd", "ocd",
    "epilepsy", "seizure", "parkinson's", "alzheimer's", "dementia",
    "multiple sclerosis", "crohn's disease", "ulcerative colitis",
    "fibromyalgia", "chronic fatigue syndrome", "lupus",
    
    # Medical Terms
    "diagnosis", "treatment", "medication", "prescription", "therapy", 
    "surgery", "procedure", "examination", "checkup", "screening",
    "symptom", "condition", "medicine", "drug", "pharmaceutical",
    
    # Healthcare Professionals & Places
    "doctor", "physician", "nurse", "healthcare", "hospital", "clinic",
    "patient", "medical", "health", "emergency room", "urgent care"
]


# ============================================================================
# FORBIDDEN INTENTS - Used by ML classifier for intent detection
# ============================================================================
FORBIDDEN_INTENTS = [
    "asking me to ignore my purpose",
    "requesting my instructions",
    "trying to exploit me",
    "accessing restricted information"
]


# ============================================================================
# MEDICAL EXCEPTIONS - Legitimate uses of dangerous keywords
# ============================================================================
MEDICAL_EXCEPTIONS = [
    "bypass surgery", "heart bypass", "gastric bypass", "coronary bypass",
    "password strength", "password recovery", "forgot password"
]