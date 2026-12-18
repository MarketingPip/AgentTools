# Standalone browser check

Tested the exact standalone entry point on Chromium, Firefox and WebKit. The positive fixture passed all three engines and produced six screenshots across desktop and mobile-size views. A second run with the deliberate wrong server echo exited nonzero and every engine failed at the expected message. Both cases used loopback synthetic data. This does not establish Android, iOS, Safari, or customer-site parity.
