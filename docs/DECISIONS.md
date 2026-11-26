# Build decisions

- Flask keeps the web interface small and suitable for a Raspberry Pi without frontend build tooling.
- Core logic lives in `robot/` using only the Python standard library so modules can be tested and reused directly by Calista AI or hardware bridges.
- The phrasebook runs locally with no API keys or outbound network requests.
- Hardware actions go through an explicit simulated adapter instead of pretending physical devices are attached.
- POST actions require a session CSRF token, HTTP responses enforce a strict Content Security Policy, and debug mode stays off.
