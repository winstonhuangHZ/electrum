"""Common action icons remain visible as the system palette changes."""
import os
import unittest

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor, QImage, QPainter, QPalette
from PyQt6.QtWidgets import QApplication

from electrum.gui.qt.modern_icons import modern_icon


class TestModernIcons(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def render_icon(self, icon, text_color):
        palette = QPalette(self.app.palette())
        palette.setColor(QPalette.ColorRole.WindowText, QColor(text_color))
        self.app.setPalette(palette)
        image = QImage(48, 48, QImage.Format.Format_ARGB32)
        image.fill(Qt.GlobalColor.transparent)
        painter = QPainter(image)
        icon.paint(painter, image.rect())
        painter.end()
        return image

    def test_common_icons_repaint_with_palette(self):
        original = self.app.palette()
        try:
            for name in ('preferences.png', 'lock.png', 'unlock.png', 'paste.png', 'qrcode.png', 'camera_dark.png'):
                icon = modern_icon(name)
                self.assertIsNotNone(icon)
                self.assertFalse(icon.isNull())
                light = self.render_icon(icon, '#101010')
                dark = self.render_icon(icon, '#f0f0f0')
                self.assertNotEqual(light, dark, name)
        finally:
            self.app.setPalette(original)

    def test_unmapped_icon_uses_upstream_fallback(self):
        self.assertIsNone(modern_icon('not-a-mapped-icon.png'))

    def test_payment_states_have_distinct_shapes(self):
        icons = [modern_icon(name) for name in
                 ('unpaid.png', 'unconfirmed.png', 'expired.png', 'confirmed.png')]
        images = [self.render_icon(icon, '#202020') for icon in icons]
        for index, image in enumerate(images):
            for other in images[index + 1:]:
                self.assertNotEqual(image, other)

    def test_confirmation_progress_icons_are_distinct(self):
        images = [self.render_icon(modern_icon(f'clock{i}.png'), '#202020')
                  for i in range(1, 6)]
        for index, image in enumerate(images):
            for other in images[index + 1:]:
                self.assertNotEqual(image, other)

    def test_network_status_variants_are_distinct(self):
        names = ('status_disconnected', 'status_waiting', 'status_lagging',
                 'status_lagging_fork', 'status_connected', 'status_connected_fork',
                 'status_connected_proxy', 'status_connected_proxy_fork')
        images = [self.render_icon(modern_icon(name + '.png'), '#202020') for name in names]
        for index, image in enumerate(images):
            for other in images[index + 1:]:
                self.assertNotEqual(image, other)
