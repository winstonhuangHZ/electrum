"""Navigation shell for the desktop wallet.

The wallet's QTabWidget remains the source of truth so existing shortcuts,
plugins and optional tabs continue to use the same interface.
"""

from PyQt6.QtCore import QEvent, QSize, Qt, QTimer
from electrum.i18n import _

from .navigation_icons import navigation_icon

from PyQt6.QtWidgets import (
    QButtonGroup, QFrame, QHBoxLayout, QLabel, QScrollArea, QSizePolicy,
    QToolButton, QVBoxLayout, QWidget,
)


class WalletNavigation(QWidget):
    def __init__(self, tabs, parent=None, *, on_preferences=None):
        super().__init__(parent)
        self.tabs = tabs
        self._palette_refresh_pending = False
        self.setObjectName('walletShell')
        self.setStyleSheet('''
            QFrame#walletSidebar { background: palette(window); border: 0; }
            QScrollArea#walletNavigation { background: transparent; border: 0; }
            QToolButton#navigationButton {
                text-align: left; border: 1px solid transparent; border-radius: 6px;
                padding: 8px 10px; background: transparent;
            }
            QToolButton#navigationButton:hover { background: palette(midlight); }
            QToolButton#navigationButton:checked {
                background: palette(highlight); color: palette(highlighted-text);
            }
            QToolButton#navigationButton:focus { border-color: palette(highlight); }
            QLabel#walletPageTitle { padding: 0; }
            QWidget#walletContent QLineEdit {
                background: palette(base); color: palette(text);
                border: 1px solid palette(mid); border-radius: 4px;
                padding: 5px 7px; selection-background-color: palette(highlight);
                selection-color: palette(highlighted-text);
            }
            QWidget#walletContent QLineEdit:focus { border-color: palette(highlight); }
            QWidget#walletContent QTabWidget::pane { border: 0; }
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
        shell_layout.addWidget(sidebar)

        content = QWidget(self)
        content.setObjectName('walletContent')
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
        self.refresh()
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

    def _current_changed(self, index):
        if button := self.button_group.button(index):
            button.setChecked(True)
        self.title.setText(self.tabs.tabText(index) if index >= 0 else '')
