"""Regression checks for the desktop wallet navigation shell."""
import os
import unittest

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from PyQt6.QtGui import QColor, QPalette
from PyQt6.QtWidgets import QApplication, QTabWidget, QWidget

from electrum.gui.qt.wallet_navigation import WalletNavigation


class TestWalletNavigation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.tabs = QTabWidget()
        for name in ('Overview', 'History', 'Send', 'Receive'):
            self.tabs.addTab(QWidget(), name)
        self.opened_preferences = False
        self.opened_balance = False
        self.shell = WalletNavigation(self.tabs, on_preferences=self.open_preferences,
                                      on_balance=self.open_balance)
        self.shell.resize(900, 600)
        self.shell.show()
        self.app.processEvents()

    def open_preferences(self):
        self.opened_preferences = True

    def open_balance(self):
        self.opened_balance = True

    def tearDown(self):
        self.shell.close()
        self.shell.deleteLater()
        self.app.processEvents()

    def test_selection_and_optional_tab_removal(self):
        # Accessibility actions can toggle a checkable button without clicking it.
        self.shell.button_group.button(2).setChecked(True)
        self.assertEqual(self.tabs.currentIndex(), 2)
        self.assertEqual(self.shell.title.text(), 'Send')
        self.tabs.removeTab(1)
        self.shell.refresh()
        self.assertEqual(self.tabs.currentWidget(), self.tabs.widget(1))
        self.assertEqual(self.shell.title.text(), 'Send')
        self.assertEqual(self.shell.button_group.checkedId(), 1)

    def test_preferences_action_does_not_change_page(self):
        self.shell.preferences_button.click()
        self.assertTrue(self.opened_preferences)
        self.assertEqual(self.tabs.currentIndex(), 0)

    def test_compact_navigation_keeps_accessible_names(self):
        self.shell.set_network_status('Offline')
        self.shell.resize(650, 500)
        self.app.processEvents()
        self.assertEqual(self.shell.sidebar.width(), 64)
        button = self.shell.button_group.button(0)
        self.assertEqual(button.text(), '')
        self.assertEqual(button.accessibleName(), 'Overview')
        self.assertEqual(self.shell.preferences_button.accessibleName(), 'Preferences')
        self.assertIn('Offline', self.shell.network_label.accessibleName())
        self.shell.network_label.click()
        self.assertTrue(self.opened_balance)
        self.shell.resize(900, 600)
        self.app.processEvents()
        self.assertEqual(self.shell.button_group.button(0).text(), 'Overview')
        self.assertIn('Offline', self.shell.network_label.text())

    def test_palette_changes_repolish_shell(self):
        original = self.app.palette()
        palette = QPalette(original)
        palette.setColor(QPalette.ColorRole.AlternateBase, QColor('#222326'))
        try:
            self.app.setPalette(palette)
            self.app.processEvents()
            self.app.processEvents()
            self.assertEqual(self.shell.sidebar.palette().color(QPalette.ColorRole.AlternateBase), QColor('#222326'))
        finally:
            self.app.setPalette(original)
            self.app.processEvents()
