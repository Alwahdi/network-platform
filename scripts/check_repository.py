"""Basic repository guard; NOT a complete security or secret scanner."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
required = ["AGENTS.md", "README.md", "SECURITY.md", "company/CHARTER.md",
    "company/OPERATING-MODEL.md", "docs/product/PRD.md", "docs/product/BACKLOG.md",
    "docs/product/ROADMAP.md", "docs/architecture/ARCHITECTURE.md", "docs/architecture/ROUTEROS.md",
    "docs/security/THREAT-MODEL.md", "docs/engineering/QUALITY.md", "docs/design/DESIGN-SYSTEM.md",
    ".agents/ROLES.md", ".agents/workflows/delivery.md", ".github/workflows/foundation.yml",
    "src/safety/policy.py", "tests/test_safety.py"]
errors = [f"Missing {name}" for name in required if not (root/name).is_file()]
for path in root.rglob("*"):
    rel = path.relative_to(root)
    if any(part in {".git", "__pycache__", ".venv", "node_modules"} for part in rel.parts):
        continue
    if not path.is_file():
        continue
    if path.suffix.lower() in {".apk", ".smali", ".zip", ".pem", ".key", ".p12", ".backup", ".rsc"} or (path.name.startswith(".env") and path.name != ".env.example"):
        errors.append(f"Forbidden artifact: {rel}")
    if path.suffix in {".md", ".py", ".yml", ".yaml", ".json", ".txt"}:
        data = path.read_text(encoding="utf-8")
        if re.search(r"(?m)^-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----$", data):
            errors.append(f"Private key marker: {rel}")
if errors:
    raise SystemExit("\n".join(errors))
print(f"Repository foundation check passed ({len(required)} required paths).")
