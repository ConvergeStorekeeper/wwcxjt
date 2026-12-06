# free signals: https://194-242-56-10.sslip.io/m/gh
# `python -m src.ingest.sec_edgar.coverage`: the coverage-card empty-cell report.
# Spec: docs/specs/coverage-card.md (requirement 8).

from src.ingest.sec_edgar.coverage.cli import main

raise SystemExit(main())
