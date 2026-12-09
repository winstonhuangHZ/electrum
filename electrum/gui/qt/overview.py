"""The wallet overview, using the existing wallet status and history model."""

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget,
)

from electrum.i18n import _


class Overview(QWidget):
    def __init__(self, window, history_list):
        super().__init__(window)
        self.window = window
        self.history_list = history_list
        layout = QVBoxLayout(self)
        layout.setSpacing(12)

        layout.addWidget(QLabel(_('Wallet balance'), self))
        self.balance = QLabel('--', self)
        balance_font = self.balance.font()
        balance_font.setPointSizeF(balance_font.pointSizeF() * 1.5)
        balance_font.setBold(True)
        self.balance.setFont(balance_font)
        self.balance.setWordWrap(True)
        self.balance.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        layout.addWidget(self.balance)

        self.network_status = QLabel(_('Loading wallet...'), self)
        self.network_status.setWordWrap(True)
        layout.addWidget(self.network_status)

        actions = QHBoxLayout()
        actions.setSpacing(8)
        send = QPushButton(_('Send'), self)
        send.clicked.connect(window.show_send_tab)
        receive = QPushButton(_('Receive'), self)
        receive.clicked.connect(window.show_receive_tab)
        for button in (send, receive):
            actions.addWidget(button)
        actions.addStretch(1)
        layout.addLayout(actions)

        separator = QFrame(self)
        separator.setFrameShape(QFrame.Shape.HLine)
        layout.addWidget(separator)

        heading = QHBoxLayout()
        activity_label = QLabel(_('History'), self)
        activity_font = activity_label.font()
        activity_font.setBold(True)
        activity_label.setFont(activity_font)
        heading.addWidget(activity_label)
        heading.addStretch(1)
        history_button = QPushButton(_('View history'), self)
        history_button.clicked.connect(window.show_history_tab)
        heading.addWidget(history_button)
        layout.addLayout(heading)

        self.history_summary = QLabel(self)
        self.history_summary.setWordWrap(True)
        layout.addWidget(self.history_summary)
        layout.addStretch(1)

        self.history_model = history_list.model()
        self.history_model.modelReset.connect(self._update_history_state)
        self.history_model.rowsInserted.connect(self._update_history_state)
        self.history_model.rowsRemoved.connect(self._update_history_state)
        self.history_model.layoutChanged.connect(self._update_history_state)
        self._update_history_state()

    def _update_history_state(self, *args):
        if self.history_model.rowCount() > 0:
            self.history_summary.setText(_('View transactions in History.'))
        else:
            self.history_summary.setText(_('No transactions to show.'))

    def update_status(self, balance, network):
        # Reuse the same synchronized balance the status bar would show.
        self.balance.setText(balance or '--')
        self.network_status.setText(network)
