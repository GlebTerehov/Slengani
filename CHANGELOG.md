# Changelog

## Initial public snapshot (2026-12-11)

- Existing inline generation, 17 character prompts, referrals, access controls and Redis persistence.
- Owner authorization by numeric ID; deployment-specific settings moved to environment variables.
- Payment ownership, currency and amount validation, atomic grant and replay protection; offline security tests.
- Explicit Docker build allowlist; sensitive files excluded from version control.
- English and Russian documentation, example configuration and security reporting instructions.

The public snapshot preserves the supplied production Python code and Docker configuration. No semantic version is assigned to the running service by this changelog.
