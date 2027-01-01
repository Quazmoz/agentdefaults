"""Defensive redaction for any vendor payload or error exposed to an agent.

This is not a substitute for keeping secrets behind the tool boundary. It is a
last-line guard for vendor responses/errors that unexpectedly echo credentials.
"""

from __future__ import annotations

from typing import Any
import re

REDACTED = "<redacted>"

_SENSITIVE_KEYS = {
    "authorization",
    "authorization_header",
    "access_token",
    "refresh_token",
    "id_token",
    "client_secret",
    "private_key",
    "private_key_id",
    "signing_secret",
    "api_key",
    "apikey",
    "password",
    "secret",
    "secret_key",
    "secret_value",
    "token",
    "oauth_token",
    "bearer_token",
    "bws_access_token",
    "credentials",
    "credentials_json",
    "service_account_json",
}

# Credential fields may be vendor-prefixed, e.g. play_service_account_credentials_json.
_SENSITIVE_SUFFIXES = (
    "_password",
    "_api_key",
    "_access_token",
    "_refresh_token",
    "_client_secret",
    "_signing_secret",
    "_private_key",
    "_credentials_json",
)


# Conservative string patterns for the credential formats this toolkit handles.
_PATTERNS = (
    re.compile(r"(?<![\w-])(?:ya29\.|GOCSPX-|1//)[A-Za-z0-9._/-]{8,}"),
    re.compile(r"(?i)(authorization\s*[:=]\s*(?:bearer|basic)\s+)[^\s,}\]]+"),
    re.compile(r"(?i)(bearer\s+)[A-Za-z0-9._~+/=-]{8,}"),
    re.compile(r"\bsk_[A-Za-z0-9._-]{8,}\b"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----.*?-----END (?:RSA |EC |OPENSSH )?PRIVATE KEY-----", re.DOTALL),
    re.compile(
        r'(?i)("(?:access_token|refresh_token|id_token|client_secret|private_key|signing_secret|api_key|apikey|password|authorization_header|authorizationHeader|bws_access_token|bwsAccessToken|service_account_credentials_json|serviceAccountCredentialsJson|play_service_account_credentials_json|playServiceAccountCredentialsJson|oauth_token|secret_key|secret_value|token|secret|credentials|service_account_json|clientSecret|accessToken|refreshToken|idToken|privateKey|apiKey|signingSecret)"\s*:\s*")(?:\\.|[^"\\])*(")'
    ),
    # Same keys as Python-repr-style single-quoted string values.
    re.compile(
        r"(?i)('(?:access_token|refresh_token|id_token|client_secret|private_key|signing_secret|api_key|apikey|password|authorization_header|authorizationHeader|bws_access_token|bwsAccessToken|service_account_credentials_json|serviceAccountCredentialsJson|play_service_account_credentials_json|playServiceAccountCredentialsJson|oauth_token|secret_key|secret_value|token|secret|credentials|service_account_json|clientSecret|accessToken|refreshToken|idToken|privateKey|apiKey|signingSecret)'\s*:\s*')[^']*(')"
    ),
    # Same keys in bare key=value form. An OAuth token endpoint echoing its
    # form-encoded request body is the realistic leak shape here, and the
    # JSON-quoted pattern above does not match it.
    re.compile(
        r"(?i)(?<![\w-])((?:access_token|refresh_token|id_token|client_secret|private_key|signing_secret|api_key|apikey|password|authorization_header|authorizationHeader|bws_access_token|bwsAccessToken|service_account_credentials_json|serviceAccountCredentialsJson|play_service_account_credentials_json|playServiceAccountCredentialsJson|oauth_token|secret_key|secret_value|token|secret|credentials|service_account_json|clientSecret|accessToken|refreshToken|idToken|privateKey|apiKey|signingSecret)\s*=\s*)[^\s&,;}\]]+"
    ),
)


def is_sensitive_key(key: object) -> bool:
    # Vendor APIs use both snake_case and camelCase for sensitive fields.
    name = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", str(key).strip())
    normalized = name.lower().replace("-", "_")
    return normalized in _SENSITIVE_KEYS or normalized.endswith(_SENSITIVE_SUFFIXES)


def redact_text(text: str) -> str:
    value = text
    for pattern in _PATTERNS:
        if pattern.groups >= 2:
            value = pattern.sub(rf"\1{REDACTED}\2", value)
        elif pattern.groups == 1:
            value = pattern.sub(rf"\1{REDACTED}", value)
        else:
            value = pattern.sub(REDACTED, value)
    return value


def redact(value: Any) -> Any:
    """Recursively redact common credential fields while preserving useful shape."""
    if isinstance(value, dict):
        return {
            key: REDACTED if is_sensitive_key(key) else redact(item)
            for key, item in value.items()
        }
    if isinstance(value, list):
        return [redact(item) for item in value]
    if isinstance(value, tuple):
        return tuple(redact(item) for item in value)
    if isinstance(value, str):
        return redact_text(value)
    return value
