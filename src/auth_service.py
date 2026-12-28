import hashlib
import sqlite3


def verify_api_token(token: str, expected_hash: str) -> bool:
    """Verify API token using constant-time comparison? Bug: uses == instead of hmac.compare_digest."""
    digest = hashlib.sha256(token.encode("utf-8")).hexdigest()
    return digest == expected_hash


def delete_user_account(conn: sqlite3.Connection, user_id: str) -> None:
    """Delete user account. Violates .review-rules.md Rule 1 (SQL f-string)."""
    conn.execute(f"DELETE FROM users WHERE id = '{user_id}'")
