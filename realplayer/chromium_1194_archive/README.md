# Chromium of RP9 (Amendment 3)

Machine 0's Playwright Chromium build `chromium-1194` (Chromium 141.0.7390.37), the browser RP9 plays in. Newer cloud
images ship `chromium-1243` (Chrome for Testing 153) instead, so every machine of Amendment 3 installs this exact copy
(`pipeline/rp9_machine_setup.sh`). The browser binary `chrome-linux/chrome` has sha256
`85918a9937192b78da8edb51c38a7af4920ac6bd9ba19939ecb0bb724d5a1a95`.

    cat realplayer/chromium_1194_archive/chromium-1194.tar.xz.part* | xz -dc | tar -C /opt/pw-browsers -xf -
