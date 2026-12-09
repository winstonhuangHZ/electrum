"""The wallet overview, using the existing wallet status and history model."""

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QAbstractItemView, QFrame, QHBoxLayout, QHeaderView, QLabel, QPushButton,
    QTreeView, QVBoxLayout, QWidget,
)

from electrum.i18n import _
from .history_list import HistoryColumns


class Overview(QWidget):
    def __init__(self, window, history_list):
        super().__init__(window)
        self.window = window
        self.history_list = history_list
        layout = QVBoxLayout(self)
        layout.setSpacing(14)

        balance_heading = QLabel(_('Wallet balance'), self)
        balance_heading.setObjectName('secondaryText')
        layout.addWidget(balance_heading)
        self.balance = QLabel('--', self)
        self.balance.setObjectName('walletBalance')
        balance_font = self.balance.font()
        balance_font.setPointSizeF(balance_font.pointSizeF() * 2.1)
        balance_font.setBold(True)
        self.balance.setFont(balance_font)
        self.balance.setWordWrap(True)
        self.balance.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        layout.addWidget(self.balance)

        self.network_status = QLabel(_('Loading wallet...'), self)
        self.network_status.setObjectName('secondaryText')
        self.network_status.setWordWrap(True)
        layout.addWidget(self.network_status)

        actions = QHBoxLayout()
        actions.setSpacing(8)
        send = QPushButton(_('Send'), self)
        send.setObjectName('primaryAction')
        send.clicked.connect(window.show_send_tab)
        receive = QPushButton(_('Receive'), self)
        receive.clicked.connect(window.show_receive_tab)
        for button in (send, receive):
            actions.addWidget(button)
        actions.addStretch(1)
        layout.addLayout(actions)

        separator = QFrame(self)
        separator.setObjectName('sectionDivider')
        separator.setFrameShape(QFrame.Shape.HLine)
        layout.addWidget(separator)

        heading = QHBoxLayout()
        activity_label = QLabel(_('Recent activity'), self)
        activity_font = activity_label.font()
        activity_font.setBold(True)
        activity_label.setFont(activity_font)
        heading.addWidget(activity_label)
        heading.addStretch(1)
        history_button = QPushButton(_('View history'), self)
        history_button.clicked.connect(window.show_history_tab)
        heading.addWidget(history_button)
        layout.addLayout(heading)

        self.history_model = history_list.model()
        self.history_preview = QTreeView(self)
        self.history_preview.setModel(self.history_model)
        self.history_preview.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.history_preview.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.history_preview.setRootIsDecorated(False)
        self.history_preview.setMaximumHeight(220)
        self.history_preview.header().setStretchLastSection(False)
        for column in HistoryColumns:
            self.history_preview.setColumnHidden(column, column not in (
                HistoryColumns.STATUS, HistoryColumns.DESCRIPTION, HistoryColumns.AMOUNT))
        self.history_preview.header().setSectionResizeMode(HistoryColumns.DESCRIPTION, QHeaderView.ResizeMode.Stretch)
        self.history_preview.header().setSectionResizeMode(HistoryColumns.STATUS, QHeaderView.ResizeMode.ResizeToContents)
        self.history_preview.header().setSectionResizeMode(HistoryColumns.AMOUNT, QHeaderView.ResizeMode.ResizeToContents)
        self.history_preview.doubleClicked.connect(self._open_history_item)
        layout.addWidget(self.history_preview)

        self.empty_state = QFrame(self)
        self.empty_state.setObjectName('emptyState')
        self.empty_state.setMinimumHeight(120)
        empty_layout = QVBoxLayout(self.empty_state)
        empty_layout.addStretch(1)
        self.history_summary = QLabel(self.empty_state)
        self.history_summary.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.history_summary.setWordWrap(True)
        empty_layout.addWidget(self.history_summary)
        empty_layout.addStretch(1)
        layout.addWidget(self.empty_state)
        layout.addStretch(1)

        self.history_model.modelReset.connect(self._update_history_state)
        self.history_model.rowsInserted.connect(self._update_history_state)
        self.history_model.rowsRemoved.connect(self._update_history_state)
        self.history_model.layoutChanged.connect(self._update_history_state)
        self._update_history_state()

    def _open_history_item(self, index):
        self.window.show_history_tab()
        self.history_list.setCurrentIndex(index)
        self.history_list.scrollTo(index)
        self.history_list.setFocus()

    def _update_history_state(self, *args):
        has_history = self.history_model.rowCount() > 0
        self.history_preview.setVisible(has_history)
        self.history_summary.setVisible(not has_history)
        self.empty_state.setVisible(not has_history)
        self.history_summary.setText(_('No transactions to show.'))

    def update_status(self, balance, network):
        # Reuse the same synchronized balance the status bar would show.
        self.balance.setText(balance or '--')
        self.network_status.setText(network)
