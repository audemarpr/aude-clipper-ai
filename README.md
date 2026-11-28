# Aude Clipper AI

Aude Clipper AI is a lightweight, local Windows clipping tool. This private repository is for reviewed source updates.

## V1.3 source

The initial V1.3 application and updater are stored in the `windows/` directory. Run the application locally; never expose the Flask development server to the public internet.

## Updating

`START.bat` checks for newer releases. **Important:** GitHub's unauthenticated release API cannot access private repositories, so the default updater safely skips updates from this private repository. Enabling fully automatic updates requires a separately approved public release feed containing no secrets, or an authenticated integration. Never put GitHub tokens in tracked files.

Always preserve `.venv/` and `data/`. Keep clips and recordings out of GitHub. Only use media for which you have permission.
