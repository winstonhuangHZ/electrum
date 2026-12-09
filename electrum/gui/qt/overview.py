"""A small starting point for common wallet actions."""

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget

from electrum.i18n import _


class Overview(QWidget):
    def __init__(self, window):
        super().__init__(window)
        layout = QVBoxLayout(self)
        layout.setSpacing(14)

        self.balance = QLabel(_('Loading wallet...'), self)
        balance_font = self.balance.font()
        balance_font.setPointSizeF(balance_font.pointSizeF() * 1.45)
        balance_font.setBold(True)
        self.balance.setFont(balance_font)
        self.balance.setWordWrap(True)
        self.balance.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        layout.addWidget(self.balance)

        self.network_status = QLabel(self)
        self.network_status.setWordWrap(True)
        layout.addWidget(self.network_status)

        actions = QHBoxLayout()
        actions.setSpacing(8)
        send = QPushButton(_('Send'), self)
        send.clicked.connect(window.show_send_tab)
        receive = QPushButton(_('Receive'), self)
        receive.clicked.connect(window.show_receive_tab)
        transactions = QPushButton(_('History'), self)
        transactions.clicked.connect(window.show_history_tab)
        for button in (send, receive, transactions):
            actions.addWidget(button)
        actions.addStretch(1)
        layout.addLayout(actions)
        layout.addStretch(1)

    def update_status(self, balance, network):
        self.balance.setText(balance or network)
        self.network_status.setText(network if balance else '')
