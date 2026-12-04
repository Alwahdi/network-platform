# Network Platform
Independent network technology venture — provisional internal name, not a registered company or trademark.

**Status: foundation v0.1.0.** No production service, router connection, user database, billing engine or user interface exists yet. This repository is an original clean-room product foundation. It contains company governance, agent instructions, product discovery, proposed architecture, safety reference code and executable tests. Do not distribute or deploy it as a finished product.

## Start here
- [AGENTS.md](AGENTS.md): mandatory agent entrypoint.
- [Company charter](company/CHARTER.md): mission, ownership and governance.
- [Product brief](docs/product/PRD.md) and [roadmap](docs/product/ROADMAP.md).
- [Architecture](docs/architecture/ARCHITECTURE.md), [risk model](docs/security/THREAT-MODEL.md), [compatibility](docs/architecture/ROUTEROS.md).
- [Quality gates](docs/engineering/QUALITY.md), [execution workflow](.agents/workflows/delivery.md), [task backlog](docs/product/BACKLOG.md).

## Verify the foundation
Requires Python 3.11+; no external packages or network required.
```sh
python3 scripts/check_repository.py
python3 -m unittest discover -s tests -v
```
The Python code is a deliberately small reference safety harness, not a decision about the final product stack. It never connects to routers. The simulator must not be used as evidence of hardware compatibility.

## Publication
Public visibility is temporarily authorized by the founder. Keep customer data, router credentials, internal sensitive business information, APKs and extracted source outside this repo. See [publishing guide](docs/engineering/PUBLISH.md). Public visibility is not a general license.
