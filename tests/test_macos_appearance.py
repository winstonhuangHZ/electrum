"""The macOS dark preference should use one native appearance and palette."""
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from PyQt6.QtCore import Qt
from electrum.gui.qt import ElectrumGui


class TestMacAppearance(unittest.TestCase):
    def test_native_dark_and_system_preferences(self):
        hints = Mock()
        app = Mock()
        app.styleHints.return_value = hints
        gui = SimpleNamespace(app=app, config=SimpleNamespace(GUI_QT_COLOR_THEME='dark'),
                              _default_qtstylesheet='', logger=Mock())
        with (patch('electrum.gui.qt.platform.is_mac', return_value=True),
              patch('electrum.gui.qt.patch_qt_stylesheet') as patch_styles,
              patch('electrum.gui.qt.ColorScheme.update_from_widget') as update_colors,
              patch('electrum.gui.qt.QWidget')):
            ElectrumGui.reload_app_stylesheet(gui)
            hints.setColorScheme.assert_called_with(Qt.ColorScheme.Dark)
            app.setStyleSheet.assert_called_with('')
            patch_styles.assert_called_with(use_dark_theme=False)
            self.assertTrue(update_colors.call_args.kwargs['force_dark'])

            gui.config.GUI_QT_COLOR_THEME = 'default'
            ElectrumGui.reload_app_stylesheet(gui)
            hints.setColorScheme.assert_called_with(Qt.ColorScheme.Unknown)
            self.assertFalse(update_colors.call_args.kwargs['force_dark'])
