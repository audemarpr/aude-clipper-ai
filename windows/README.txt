Aude Clipper AI V1.3 Windows Update

This repository is private. The updater's GitHub unauthenticated release API cannot retrieve private releases, so automatic remote updates will be skipped until a securely authenticated release feed or an approved public release distribution is configured.

To install the new launcher on an existing V1.2 installation, back up your AI Clipper folder, then use the matching files supplied in the V1.3 downloadable ZIP (it includes app.py, updater.py, START.bat, README.txt and version.txt). Do not replace or delete your .venv or data folder. Open START.bat to launch the app. Do not run the server over the public internet.

The updater checks only on launch, verifies a SHA-256 checksum, and backs up application files. Updates must be packaged as a ZIP containing exactly app.py, README.txt and version.txt, with the SHA-256 in a second release asset. The updater itself is not updated remotely.
