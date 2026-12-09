# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in Research Audit Toolkit (for example,
unsafe file handling in a Python utility, path traversal, or command injection),
please report it responsibly via GitHub's private vulnerability reporting
feature (Security Advisories) on the repository, or by opening a minimal issue
requesting a private contact channel if advisories are unavailable.

Please include:
- A clear description of the issue and affected file(s)
- Steps to reproduce or a minimal proof of concept
- Potential impact

Do not include sensitive data, unpublished manuscripts, or credentials in
public issue reports.

## API Keys and Credentials

- This repository does not require or bundle API keys, tokens, or credentials.
- Never commit `.env` files, API keys, or authentication tokens.

## Handling Unpublished Manuscripts and Research Data

- **Privacy:** When using these skills with cloud-hosted AI platforms, your
  manuscripts, figures, and codebases are subject to that platform's data
  handling and privacy policies.
- **Local Execution:** The Python utilities (`extract_citations.py` and
  `figure_audit.py`) run locally and do not transmit data over the network.
- **Test Fixtures:** Never commit private, unpublished, or copyrighted
  research manuscripts to `tests/fixtures/` or `examples/`.
