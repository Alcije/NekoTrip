# Build decisions

- Flask was chosen because it keeps the first interface small and easy to run on a Raspberry Pi.
- The phrasebook is local so the demo works without an API key or network connection.
- Hardware-dependent actions return explicit simulation messages instead of pretending a device is connected.
- Debug mode is disabled in the runnable entry point.
