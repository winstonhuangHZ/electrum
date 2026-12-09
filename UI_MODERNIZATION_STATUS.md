# Personal desktop UI work in progress

This branch is an experimental desktop UI redesign. It is not ready for use with real funds.
The navigation and overview are in progress; the existing send, receive, settings,
wallet creation and transaction confirmation interfaces have not yet been fully redesigned.

Testing so far has used an isolated offline testnet wallet. The main window responds to
palette changes, but Electrum's existing per-widget semantic colors and dialogs have not
all been verified for live system appearance changes.

On macOS with Qt 6.9, exposing the central widget to accessibility clients led to a crash
while creating a receive request. An isolated Qt 6.12.1 test did not reproduce the crash;
the macOS build now targets Qt 6.12.1 and macOS 14 or later. This changes upstream macOS 12
compatibility and still needs a successful packaged build and broader accessibility testing.

The macOS workflow builds unsigned artifacts from branch commits. A successful build is not
an audit or a guarantee that the application is safe for real funds.
