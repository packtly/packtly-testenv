from pathlib import Path
from typing import Tuple

def resolve_aptly_credentials(credentials_file: Path) -> Tuple[str, str]:
    config: dict[str, str] = {}

    with credentials_file.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            # Skip empty lines and comments
            if not line or line.startswith("#"):
                continue

            if "=" not in line:
                continue

            key, value = line.split("=", 1)
            config[key.strip()] = value.strip()

    username = config.get("username")
    password = config.get("password")

    if username is None or password is None:
        raise ValueError(
            f"Missing username or password in credentials file: {credentials_file}"
        )

    return username, password