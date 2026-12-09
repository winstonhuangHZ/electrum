"""Navigation shell for the desktop wallet.

The wallet's QTabWidget remains the source of truth so existing shortcuts,
plugins and optional tabs continue to use the same interface.
"""

from PyQt6.QtCore import QEvent, QSize, Qt, QTimer
from electrum.i18n import _

from .navigation_icons import electrum_mark, navigation_icon
from .desktop_style import wallet_stylesheet

from PyQt6.QtWidgets import (
    QButtonGroup, QFrame, QHBoxLayout, QLabel, QScrollArea, QSizePolicy,
    QToolButton, QVBoxLayout, QWidget, QApplication,
)


class WalletNavigation(QWidget):
    def __init__(self, tabs, parent=None, *, on_preferences=None, on_balance=None, force_dark=False):
        super().__init__(parent)
        self.tabs = tabs
        self._palette_refresh_pending = False
        self.setObjectName('walletShell')
        self.force_dark = force_dark
        self.setStyleSheet(wallet_stylesheet(QApplication.palette(), force_dark=self.force_dark))

        shell_layout = QHBoxLayout(self)
        shell_layout.setContentsMargins(0, 0, 0, 0)
        shell_layout.setSpacing(0)

        sidebar = self.sidebar = QFrame(self)
        sidebar.setObjectName('walletSidebar')
        sidebar.setFixedWidth(190)
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(0, 20, 0, 12)
        sidebar_layout.setSpacing(12)
        brand = self.brand = QWidget(sidebar)
        brand_layout = QHBoxLayout(brand)
        brand_layout.setContentsMargins(18, 0, 12, 0)
        brand_layout.setSpacing(8)
        self.brand_icon = QLabel(brand)
        self.brand_icon.setAccessibleName(_('Electrum'))
        brand_layout.addWidget(self.brand_icon)
        brand_label = QLabel('Electrum', brand)
        brand_font = brand_label.font()
        brand_font.setPointSizeF(brand_font.pointSizeF() * 1.15)
        brand_font.setBold(True)
        brand_label.setFont(brand_font)
        brand_layout.addWidget(brand_label)
        brand_layout.addStretch(1)
        sidebar_layout.addWidget(brand)

        self.navigation = QScrollArea(sidebar)
        self.navigation.setObjectName('walletNavigation')
        self.navigation.setAccessibleName(_('Wallet navigation'))
        self.navigation.setWidgetResizable(True)
        self.navigation.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        navigation_content = QWidget()
        navigation_content.setObjectName('navigationContent')
        navigation_content.setStyleSheet('QWidget#navigationContent { background: transparent; }')
        self.navigation_layout = QVBoxLayout(navigation_content)
        self.navigation_layout.setContentsMargins(8, 0, 8, 0)
        self.navigation_layout.setSpacing(4)
        self.navigation_layout.addStretch(1)
        self.navigation.setWidget(navigation_content)
        self.button_group = QButtonGroup(self)
        self.button_group.setExclusive(True)
        self.button_group.idToggled.connect(self._navigation_toggled)
        sidebar_layout.addWidget(self.navigation, 1)
        self.preferences_button = None
        if on_preferences:
            self.preferences_button = QToolButton(sidebar)
            self.preferences_button.setObjectName('navigationButton')
            self.preferences_button.setAccessibleName(_('Preferences'))
            self.preferences_button.setToolTip(_('Preferences'))
            self.preferences_button.setIconSize(QSize(20, 20))
            self.preferences_button.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)
            self.preferences_button.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
            self.preferences_button.clicked.connect(on_preferences)
            preferences_layout = QHBoxLayout()
            preferences_layout.setContentsMargins(8, 0, 8, 0)
            preferences_layout.addWidget(self.preferences_button)
            sidebar_layout.addLayout(preferences_layout)
        self.network_label = QToolButton(sidebar)
        self.network_label.setObjectName('sidebarStatus')
        self.network_label.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        if on_balance:
            self.network_label.clicked.connect(on_balance)
        self._network_text = ''
        sidebar_layout.addWidget(self.network_label, 0, Qt.AlignmentFlag.AlignLeft)
        shell_layout.addWidget(sidebar)

        content = QWidget(self)
        content.setObjectName('walletContent')
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(26, 20, 26, 16)
        content_layout.setSpacing(14)
        self.title = QLabel(content)
        self.title.setObjectName('walletPageTitle')
        title_font = self.title.font()
        title_font.setPointSizeF(title_font.pointSizeF() * 1.45)
        title_font.setBold(True)
        self.title.setFont(title_font)
        content_layout.addWidget(self.title)
        title_divider = QFrame(content)
        title_divider.setObjectName('sectionDivider')
        title_divider.setFrameShape(QFrame.Shape.HLine)
        content_layout.addWidget(title_divider)
        tabs.tabBar().hide()
        tabs.setDocumentMode(True)
        tabs.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        content_layout.addWidget(tabs, 1)
        shell_layout.addWidget(content, 1)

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
        self.setStyleSheet(wallet_stylesheet(QApplication.palette(), force_dark=self.force_dark))
        self.refresh()
        self._palette_refresh_pending = False

    def resizeEvent(self, event):
        super().resizeEvent(event)
        compact = self.width() < 760
        if compact != self._compact:
            self._compact = compact
            self.sidebar.setFixedWidth(64 if compact else 190)
            self.brand.setVisible(not compact)
            self.refresh()

    def refresh(self):
        """Reflect optional tabs added or removed through the View menu."""
        self.brand_icon.setPixmap(electrum_mark(self.palette()))
        self.set_network_status(self._network_text)
        if self.preferences_button:
            self.preferences_button.setText('' if self._compact else _('Preferences'))
            self.preferences_button.setIcon(navigation_icon('settings', self.palette()))
        focused = self.button_group.checkedId() if any(
            button.hasFocus() for button in self.button_group.buttons()) else -1
        for button in self.button_group.buttons():
            self.button_group.removeButton(button)
            self.navigation_layout.removeWidget(button)
            button.deleteLater()
        for index in range(self.tabs.count()):
            label = self.tabs.tabText(index)
            icon_name = self.tabs.widget(index).property('navigationIcon')
            icon = navigation_icon(icon_name, self.palette()) if icon_name else self.tabs.tabIcon(index)
            button = QToolButton()
            button.setObjectName('navigationButton')
            button.setAccessibleName(label)
            button.setToolTip(label)
            button.setIcon(icon)
            button.setIconSize(QSize(20, 20))
            button.setText('' if self._compact else label)
            button.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)
            button.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
            button.setCheckable(True)
            button.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
            self.button_group.addButton(button, index)
            self.navigation_layout.insertWidget(index, button)
        self._current_changed(self.tabs.currentIndex())
        if focused >= 0 and (button := self.button_group.button(self.tabs.currentIndex())):
            button.setFocus()

    def _navigation_toggled(self, index, checked):
        if checked:
            self.tabs.setCurrentIndex(index)

    def set_network_status(self, text):
        self._network_text = text
        self.network_label.setText(('●' if self._compact else '●  ' + text) if text else '')
        description = text + ' · ' + _('View balance details') if text else ''
        self.network_label.setAccessibleName(description)
        self.network_label.setToolTip(description)

    def _current_changed(self, index):
        if button := self.button_group.button(index):
            button.setChecked(True)
        self.title.setText(self.tabs.tabText(index) if index >= 0 else '')
