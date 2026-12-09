"""Keep recipient validation styling in sync with the application theme."""
import unittest
from types import SimpleNamespace
from unittest.mock import Mock

from electrum.gui.qt.paytoedit import PayToEdit
from electrum.gui.qt.util import ColorScheme


class TestRecipientTheme(unittest.TestCase):
    def test_semantic_color_is_reapplied_and_explicit_style_clears_it(self):
        original = ColorScheme.dark_scheme
        editor = SimpleNamespace(_semantic_color=None, line_edit=Mock(), text_edit=Mock())
        editor.refresh_semantic_color = lambda: PayToEdit.refresh_semantic_color(editor)
        try:
            ColorScheme.dark_scheme = False
            PayToEdit.set_semantic_color(editor, ColorScheme.RED)
            light = editor.line_edit.setStyleSheet.call_args.args[0]
            ColorScheme.dark_scheme = True
            editor.refresh_semantic_color()
            dark = editor.line_edit.setStyleSheet.call_args.args[0]
            self.assertNotEqual(light, dark)
            self.assertEqual(editor.text_edit.setStyleSheet.call_args.args[0], dark)
            PayToEdit.setStyleSheet(editor, '')
            editor.refresh_semantic_color()
            self.assertIsNone(editor._semantic_color)
            self.assertEqual(editor.line_edit.setStyleSheet.call_args.args[0], '')
        finally:
            ColorScheme.dark_scheme = original
