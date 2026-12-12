# LMG Consent Keeper 1.0.0 (traveltalk.dk)

Install on traveltalk.dk only (traveltalk.travel already works). Activation purges the LiteSpeed cache.

Settings (no code):
1. Complianz > Settings > Consent (Cookie banner/General): turn on "Set cookies on root domain".
2. LiteSpeed Cache > Toolbox > Purge: "Purge All" and "Purge All - QUIC.cloud" (the edge serves https://traveltalk.dk/sv/ without the www redirect).
3. Avoid re-running the Complianz wizard or re-saving the banner unless needed: each save that changes the policy asks every visitor again (.dk is at policy 35, .travel at 5).

Check after install: view source of any .dk page; complianz.min.js must load as `<script defer src=...>`, not `type="litespeed/javascript"`.
