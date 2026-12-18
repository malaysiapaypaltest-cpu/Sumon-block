"""Save bot token and optional forwarder bot tokens for BEAST NUMBER."""
import hashlib
import json
import secrets
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOX = HERE / "d.bin"


def main():
    if len(sys.argv) < 3:
        print("Usage: python3 set_token.py BOT_TOKEN ADMIN_TELEGRAM_ID [admin_password] [forwarder_tokens_csv]")
        raise SystemExit(2)
    token = sys.argv[1].strip()
    admin_id = sys.argv[2].strip()
    password = (sys.argv[3] if len(sys.argv) > 3 else "changeme12").encode()
    forwarders = []
    if len(sys.argv) > 4 and sys.argv[4].strip():
        forwarders = [t.strip() for t in sys.argv[4].split(",") if ":" in t.strip()]
    if ":" not in token or not admin_id.isdigit():
        raise SystemExit("Need a BotFather token and a numeric Telegram user id.")
    if BOX.exists() and not forwarders:
        try:
            existing = json.loads(BOX.read_bytes().decode())
            if isinstance(existing.get("b"), list):
                forwarders = [str(t).strip() for t in existing["b"] if str(t).strip()]
        except Exception:
            pass
    salt = secrets.token_bytes(16)
    iters = 200_000
    digest = hashlib.pbkdf2_hmac("sha256", password, salt, iters)
    packed = {
        "a": token,
        "b": forwarders,
        "c": salt.hex(),
        "d": digest.hex(),
        "e": iters,
        "f": max(8, len(password)),
        "g": admin_id,
    }
    BOX.write_bytes(json.dumps(packed).encode())
    BOX.chmod(0o600)
    print("Saved for BEAST NUMBER.")


if __name__ == "__main__":
    main()
