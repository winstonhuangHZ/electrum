# Personal desktop UI work in progress

This branch is an experimental desktop UI redesign. It is not ready for use with real funds.
The navigation and overview are in progress; the existing send, receive, settings,
wallet creation and transaction confirmation interfaces have not yet been fully redesigned.

Testing so far has used an isolated offline testnet wallet. The main window responds to
palette changes, but Electrum's existing per-widget semantic colors and dialogs have not
all been verified for live system appearance changes.

On macOS with Qt 6.9, exposing the entire central widget to accessibility clients led to
an application crash while creating a receive request. The central container has temporarily
been restored to the upstream structure, which avoids that observed crash but does not expose
its contents in the macOS accessibility tree. This needs a proper fix and further testing.

The macOS workflow builds unsigned artifacts from branch commits. A successful build is not
an audit or a guarantee that the application is safe for real funds.
