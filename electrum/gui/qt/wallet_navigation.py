"""Navigation shell for the desktop wallet.

The wallet's QTabWidget remains the source of truth so existing shortcuts,
plugins and optional tabs continue to use the same interface.
"""

from PyQt6.QtCore import QEvent, QSignalBlocker, QSize, Qt, QTimer
from electrum.i18n import _

from PyQt6.QtWidgets import (
    QAbstractItemView, QFrame, QHBoxLayout, QLabel, QListWidget,
    QListWidgetItem, QSizePolicy, QVBoxLayout, QWidget,
)


class WalletNavigation(QWidget):
    def __init__(self, tabs, parent=None):
        super().__init__(parent)
        self.tabs = tabs
        self._palette_refresh_pending = False
        self.setObjectName('walletShell')
        self.setStyleSheet('''
            QFrame#walletSidebar { background: palette(window); border: 0; }
            QListWidget#walletNavigation {
                background: transparent; border: 0; outline: 0;
            }
            QListWidget#walletNavigation::item {
                padding: 9px 10px; margin: 2px 8px; border-radius: 6px;
            }
            QListWidget#walletNavigation::item:selected {
                background: palette(highlight); color: palette(highlighted-text);
            }
            QLabel#walletPageTitle { padding: 0; }
        ''')

        shell_layout = QHBoxLayout(self)
        shell_layout.setContentsMargins(0, 0, 0, 0)
        shell_layout.setSpacing(0)

        sidebar = self.sidebar = QFrame(self)
        sidebar.setObjectName('walletSidebar')
        sidebar.setFixedWidth(170)
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(0, 18, 0, 12)
        sidebar_layout.setSpacing(12)
        brand = self.brand = QLabel('Electrum', sidebar)
        brand_font = brand.font()
        brand_font.setPointSizeF(brand_font.pointSizeF() * 1.15)
        brand_font.setBold(True)
        brand.setFont(brand_font)
        brand.setContentsMargins(18, 0, 0, 0)
        sidebar_layout.addWidget(brand)

        self.navigation = QListWidget(sidebar)
        self.navigation.setObjectName('walletNavigation')
        self.navigation.setAccessibleName(_('Wallet navigation'))
        self.navigation.setIconSize(QSize(20, 20))
        self.navigation.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.navigation.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        sidebar_layout.addWidget(self.navigation, 1)
        shell_layout.addWidget(sidebar)

        content = QWidget(self)
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(18, 16, 18, 12)
        content_layout.setSpacing(10)
        self.title = QLabel(content)
        self.title.setObjectName('walletPageTitle')
        title_font = self.title.font()
        title_font.setPointSizeF(title_font.pointSizeF() * 1.45)
        title_font.setBold(True)
        self.title.setFont(title_font)
        content_layout.addWidget(self.title)
        tabs.tabBar().hide()
        tabs.setDocumentMode(True)
        tabs.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        content_layout.addWidget(tabs, 1)
        shell_layout.addWidget(content, 1)

        self.navigation.currentRowChanged.connect(tabs.setCurrentIndex)
        tabs.currentChanged.connect(self._current_changed)
        self._compact = False
        self.refresh()

    def changeEvent(self, event):
        super().changeEvent(event)
        if event.type() == QEvent.Type.PaletteChange and not self._palette_refresh_pending:
            # Qt stylesheets cache palette() values. Reapply after a system
            # appearance change so the shell and its children pick up new colors.
            self._palette_refresh_pending = True
            QTimer.singleShot(0, self._refresh_palette_styles)

    def _refresh_palette_styles(self):
        self.setStyleSheet(self.styleSheet())
        self._palette_refresh_pending = False

    def resizeEvent(self, event):
        super().resizeEvent(event)
        compact = self.width() < 760
        if compact != self._compact:
            self._compact = compact
            self.sidebar.setFixedWidth(64 if compact else 170)
            self.brand.setVisible(not compact)
            self.refresh()

    def refresh(self):
        """Reflect optional tabs added or removed through the View menu."""
        self.navigation.blockSignals(True)
        self.navigation.clear()
        for index in range(self.tabs.count()):
            label = self.tabs.tabText(index)
            item = QListWidgetItem(self.tabs.tabIcon(index), "" if self._compact else label)
            item.setToolTip(label)
            item.setData(Qt.ItemDataRole.AccessibleTextRole, label)
            self.navigation.addItem(item)
        self.navigation.setCurrentRow(self.tabs.currentIndex())
        self.navigation.blockSignals(False)
        self._current_changed(self.tabs.currentIndex())

    def _current_changed(self, index):
        with QSignalBlocker(self.navigation):
            self.navigation.setCurrentRow(index)
        self.title.setText(self.tabs.tabText(index) if index >= 0 else '')
