"""The overview must reflect the existing history model and status."""
import os
import unittest

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from PyQt6.QtGui import QStandardItem, QStandardItemModel
from PyQt6.QtWidgets import QApplication, QTreeView, QWidget

from electrum.gui.qt.history_list import HistoryColumns
from electrum.gui.qt.overview import Overview


class FakeWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.history_opened = False

    def show_send_tab(self):
        pass

    def show_receive_tab(self):
        pass

    def show_history_tab(self):
        self.history_opened = True


class TestWalletOverview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.window = FakeWindow()
        self.history = QTreeView(self.window)
        self.model = QStandardItemModel(0, len(HistoryColumns), self.history)
        self.history.setModel(self.model)
        self.overview = Overview(self.window, self.history)

    def tearDown(self):
        self.window.deleteLater()
        self.app.processEvents()

    def test_history_summary_changes_with_model(self):
        self.assertEqual(self.overview.history_summary.text(), 'No transactions to show.')
        self.model.appendRow([QStandardItem('transaction')])
        self.assertFalse(self.overview.history_preview.isHidden())
        self.assertTrue(self.overview.history_summary.isHidden())
        self.model.removeRow(0)
        self.assertEqual(self.overview.history_summary.text(), 'No transactions to show.')

    def test_opening_history_item_selects_existing_row(self):
        self.model.appendRow([QStandardItem('transaction')])
        index = self.model.index(0, 0)
        self.overview._open_history_item(index)
        self.assertTrue(self.window.history_opened)
        self.assertEqual(self.history.currentIndex(), index)

    def test_missing_balance_is_not_zero(self):
        self.overview.update_status('', 'Offline')
        self.assertEqual(self.overview.balance.text(), '--')
        self.assertEqual(self.overview.network_status.text(), 'Offline')
