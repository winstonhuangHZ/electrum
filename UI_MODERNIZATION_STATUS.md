# Personal desktop UI work in progress

This branch is an experimental desktop UI redesign. It is not ready for use with real funds.
Navigation, overview, send, receive and the wallet creation shell have been reworked.
The main wallet shell now uses neutral theme tokens and an original Electrum mark;
the supplied overview reference is saved under design/references.
Settings have been regrouped and stale transaction-fee displays cleared. Transaction
confirmation, error states and the remaining advanced workflows still need further design
and validation.

Common action, transaction-confirmation and payment-status icons now use palette-aware
vector artwork, as do network states and several wizard illustrations. Some specialized
plugin and wizard assets still use upstream artwork.

Testing so far has used an isolated offline testnet wallet. The main window responds to
palette changes, but Electrum's existing per-widget semantic colors and dialogs have not
all been verified for live system appearance changes.

On macOS with Qt 6.9, exposing the central widget to accessibility clients led to a crash
while creating a receive request. An isolated Qt 6.12.1 test did not reproduce the crash;
the macOS build now targets Qt 6.12.1 and macOS 14 or later. This changes upstream macOS 12
compatibility; the unsigned workflow has produced a build, but the packaged application and
broader accessibility behavior still need validation.

The macOS workflow builds unsigned artifacts from branch commits. A successful build is not
an audit or a guarantee that the application is safe for real funds.
