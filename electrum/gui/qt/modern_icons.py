"""Small palette-aware vector icons for common desktop actions.

Unmapped icons continue to use Electrum's original assets, particularly where
an icon carries a transaction or network state not represented here.
"""

from PyQt6.QtCore import QByteArray, QRect, QRectF, Qt
from PyQt6.QtGui import QIcon, QIconEngine, QPainter, QPalette, QPixmap
from PyQt6.QtSvg import QSvgRenderer
from PyQt6.QtWidgets import QApplication

_PATHS = {
    'settings': '<circle cx="12" cy="12" r="3"/><path d="M12 3v2m0 14v2M3 12h2m14 0h2M5.6 5.6l1.5 1.5m9.8 9.8 1.5 1.5m0-12.8-1.5 1.5M7.1 16.9l-1.5 1.5"/>',
    'lock': '<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3m-4 4v3"/>',
    'unlock': '<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 7-2.6M12 14v3"/>',
    'seed': '<circle cx="8" cy="15" r="4"/><path d="m11 12 7-7 2 2-2 2 1 1-2 2-1-1-3 3M7 15h.01"/>',
    'copy': '<rect x="8" y="7" width="12" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2h2"/>',
    'paste': '<path d="M9 4H6a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2h-3"/><rect x="9" y="2" width="6" height="4" rx="1"/><path d="M8 11h8M8 15h8"/>',
    'file': '<path d="M6 3h8l4 4v14H6zM14 3v5h4"/>',
    'qr': '<path d="M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h2v2h-2zM18 14h2v2h-2zM14 18h2v2h-2zM18 18h2v2h-2z"/>',
    'camera': '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="m7 7 1.5-3h7L17 7"/><circle cx="12" cy="13.5" r="3.5"/>',
    'warning': '<path d="M12 3 2.8 20h18.4zM12 9v5m0 3h.01"/>',
    'info': '<circle cx="12" cy="12" r="9"/><path d="M12 11v5m0-8h.01"/>',
    'pending': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
    'inflight': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2M4 4l2 2"/>',
    'expired': '<circle cx="12" cy="12" r="9"/><path d="M9 9l6 6m0-6-6 6"/>',
    'confirmed': '<circle cx="12" cy="12" r="9"/><path d="m8 12 2.5 2.5L16 9"/>',
    'bitcoin': '<circle cx="12" cy="12" r="9"/><path d="M9.5 8h3.5a2 2 0 0 1 0 4H9.5zM9.5 12h4a2 2 0 0 1 0 4h-4zM11 6.5V8m2-1.5V8M11 16v1.5m2-1.5v1.5"/>',
    'lightning': '<path d="M13 3 6 13h5l-1 8 8-11h-5z"/>',
    'lightning_off': '<path d="M13 3 6 13h5l-1 8 8-11h-5zM3 3l18 18"/>',
    'update': '<path d="M20 7v5h-5M4 17v-5h5M5.5 9A7 7 0 0 1 18 7l2 5M4 12l2 5a7 7 0 0 0 12.5-2"/>',
    'chevron': '<path d="m9 5 7 7-7 7"/>',
    'offline_tx': '<circle cx="12" cy="12" r="9"/><path d="M8 12h8M4 4l16 16"/>',
    'clock1': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2M12 3v2"/>',
    'clock2': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2M12 3v2M21 12h-2"/>',
    'clock3': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2M12 3v2M21 12h-2M12 21v-2"/>',
    'clock4': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2M12 3v2M21 12h-2M12 21v-2M3 12h2"/>',
    'clock5': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2M12 3v2M21 12h-2M12 21v-2M3 12h2M18.4 5.6l-1.4 1.4"/>',
    'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c-4 4-4 14 0 18M12 3c4 4 4 14 0 18"/>',
    'screen': '<rect x="3" y="4" width="18" height="14" rx="2"/><path d="M8 21h8m-4-3v3"/><rect x="12" y="10" width="6" height="5" rx="1"/>',
    'bookmark': '<path d="M6 3h12v18l-6-4-6 4z"/>',
    'bookmark_add': '<path d="M6 3h12v18l-6-4-6 4zM9 9h6m-3-3v6"/>',
    'bookmark_remove': '<path d="M6 3h12v18l-6-4-6 4zM9 9h6"/>',
    'network_off': '<path d="M3 8a14 14 0 0 1 17 1M6 12a9 9 0 0 1 10 0M9 16a4 4 0 0 1 5 0M12 20h.01M3 3l18 18"/>',
    'network_wait': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'network_lag': '<path d="M3 8a14 14 0 0 1 18 0M6 12a9 9 0 0 1 12 0M9 16a4 4 0 0 1 6 0M12 20h.01"/><path d="M20 14v3m0 3h.01"/>',
    'network_connected': '<path d="M3 8a14 14 0 0 1 18 0M6 12a9 9 0 0 1 12 0M9 16a4 4 0 0 1 6 0M12 20h.01"/>',
    'network_proxy': '<path d="M3 8a14 14 0 0 1 18 0M6 12a9 9 0 0 1 12 0M9 16a4 4 0 0 1 5-1"/><rect x="16" y="15" width="5" height="5" rx="1"/><path d="M17.5 15v-1a1 1 0 0 1 2 0v1"/>',
    'network_fork': '<path d="M3 8a14 14 0 0 1 18 0M6 12a9 9 0 0 1 10-1M9 16a4 4 0 0 1 4-1M17 13v3m0 0 3 3m-3-3-3 3"/>',
    'network_proxy_fork': '<path d="M3 8a14 14 0 0 1 18 0M6 12a9 9 0 0 1 10-1M10 15v3m0-1-3 3m3-3 3 3"/><rect x="16" y="15" width="5" height="5" rx="1"/><path d="M17.5 15v-1a1 1 0 0 1 2 0v1"/>',
    'network_lag_fork': '<path d="M3 8a14 14 0 0 1 18 0M6 12a9 9 0 0 1 10-1M10 15v3m0-1-3 3m3-3 3 3M20 14v3m0 3h.01"/>',
}

_NAMES = {
    'preferences': 'settings', 'lock': 'lock', 'unlock': 'unlock', 'seed': 'seed',
    'copy': 'copy', 'copy_bw': 'copy', 'paste': 'paste', 'file': 'file',
    'qrcode': 'qr', 'qrcode_white': 'qr', 'qr_file': 'qr',
    'camera_dark': 'camera', 'camera_white': 'camera',
    'warning': 'warning', 'info': 'info', 'bitcoin': 'bitcoin',
    'unpaid': 'pending', 'unconfirmed': 'inflight', 'expired': 'expired',
    'confirmed': 'confirmed',
    'lightning': 'lightning', 'lightning_disconnected': 'lightning_off',
    'update': 'update', 'chevron-right': 'chevron',
    'offline_tx': 'offline_tx', 'clock1': 'clock1', 'clock2': 'clock2',
    'clock3': 'clock3', 'clock4': 'clock4', 'clock5': 'clock5',
    'globe': 'globe', 'picture_in_picture': 'screen', 'bookmark': 'bookmark',
    'bookmark_add': 'bookmark_add', 'bookmark_remove': 'bookmark_remove',
    'status_disconnected': 'network_off', 'status_waiting': 'network_wait',
    'status_lagging': 'network_lag', 'status_lagging_fork': 'network_lag_fork',
    'status_connected': 'network_connected', 'status_connected_fork': 'network_fork',
    'status_connected_proxy': 'network_proxy',
    'status_connected_proxy_fork': 'network_proxy_fork',
}


class _PaletteIconEngine(QIconEngine):
    def __init__(self, name):
        super().__init__()
        self.name = name

    def clone(self):
        return _PaletteIconEngine(self.name)

    def paint(self, painter, rect, mode, state):
        app = QApplication.instance()
        palette = app.palette() if app else QPalette()
        group = QPalette.ColorGroup.Disabled if mode == QIcon.Mode.Disabled else QPalette.ColorGroup.Active
        role = QPalette.ColorRole.HighlightedText if mode == QIcon.Mode.Selected else QPalette.ColorRole.WindowText
        color = palette.color(group, role)
        if mode not in (QIcon.Mode.Disabled, QIcon.Mode.Selected):
            dark = palette.color(QPalette.ColorRole.Window).lightness() < 128
            if self.name in ('warning', 'pending', 'inflight', 'network_wait', 'network_lag', 'network_lag_fork', 'network_fork', 'network_proxy_fork'):
                color.setNamedColor('#f0b45e' if dark else '#8b4c00')
            elif self.name in ('confirmed', 'network_connected', 'network_proxy'):
                color.setNamedColor('#77cf96' if dark else '#18723c')
            elif self.name in ('expired', 'network_off'):
                color.setNamedColor('#e89393' if dark else '#a63434')
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" '
               f'fill="none" stroke="{color.name()}" stroke-width="1.7" '
               f'stroke-linecap="round" stroke-linejoin="round">{_PATHS[self.name]}</svg>')
        QSvgRenderer(QByteArray(svg.encode('utf-8'))).render(painter, QRectF(rect))

    def pixmap(self, size, mode, state):
        pixmap = QPixmap(size)
        pixmap.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pixmap)
        self.paint(painter, QRect(0, 0, size.width(), size.height()), mode, state)
        painter.end()
        return pixmap


def modern_icon(icon_basename):
    name = _NAMES.get(icon_basename.rsplit('.', 1)[0])
    return QIcon(_PaletteIconEngine(name)) if name else None
