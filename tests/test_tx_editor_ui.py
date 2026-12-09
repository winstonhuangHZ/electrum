"""Safety-relevant presentation checks for the transaction editor."""
import unittest
import os
from types import SimpleNamespace
from unittest.mock import Mock

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
from PyQt6.QtGui import QColor, QPalette
from PyQt6.QtWidgets import QApplication

from electrum.gui.qt.confirm_tx_dialog import TxEditor


class TestTxEditorLabels(unittest.TestCase):
    def test_error_color_tracks_the_current_palette(self):
        app = QApplication.instance() or QApplication([])
        original = app.palette()
        editor = SimpleNamespace(_force_dark=False, error='Not enough funds', messages=[], message_label=Mock())
        try:
            palette = QPalette(original)
            palette.setColor(QPalette.ColorRole.Window, QColor('#ffffff'))
            app.setPalette(palette)
            TxEditor._update_message(editor)
            self.assertIn('#7c1111', editor.message_label.setStyleSheet.call_args.args[0])
            palette.setColor(QPalette.ColorRole.Window, QColor('#202023'))
            app.setPalette(palette)
            TxEditor._update_message(editor)
            self.assertIn('#f18c8c', editor.message_label.setStyleSheet.call_args.args[0])
            editor.message_label.setText.assert_called_with('Not enough funds')
        finally:
            app.setPalette(original)

    def test_clears_stale_fee_when_transaction_disappears(self):
        editor = SimpleNamespace(
            _update_amount_label=Mock(), not_enough_funds=False, tx=None,
            fee_label=Mock(), size_label=Mock(), fiat_fee_label=Mock(),
            set_feerounding_visibility=Mock(), _clear_extra_fees=Mock(),
            send_change_to_lightning_available=Mock(return_value=False),
            change_to_ln_swap_providers_button=Mock(),
            _update_send_button=Mock(), _update_message=Mock(),
        )
        TxEditor._update_widgets(editor)
        editor.fee_label.setText.assert_called_once_with('--')
        editor.size_label.setAmount.assert_called_once_with(None)
        editor.fiat_fee_label.setAmount.assert_called_once_with(None)
        editor._clear_extra_fees.assert_called_once_with()

    def test_empty_rate_does_not_display_a_unit_alone(self):
        editor = SimpleNamespace(
            feerate_e=Mock(), feerate_label=Mock(),
        )
        editor.feerate_e.text.return_value = ''
        editor.feerate_e.base_unit.return_value = 'sat/vbyte'
        TxEditor.update_feerate_label(editor)
        editor.feerate_label.setText.assert_called_once_with('')

        editor.feerate_e.text.return_value = '3.5'
        TxEditor.update_feerate_label(editor)
        editor.feerate_label.setText.assert_called_with('3.5 sat/vbyte')
