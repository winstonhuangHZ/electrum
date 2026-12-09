"""Monochrome, palette-aware icons for the wallet navigation."""

from PyQt6.QtCore import QByteArray, QRectF, Qt
from PyQt6.QtGui import QIcon, QPainter, QPalette, QPixmap
from PyQt6.QtSvg import QSvgRenderer
from electrum.util import resource_path

# Strokes share the same 24-unit grid, weight and rounded ends.
_PATHS = {
    'overview': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M8 15h3"/>',
    'history': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3.5 2"/>',
    'send': '<path d="M4 12h15M14 7l5 5-5 5"/>',
    'receive': '<path d="M20 12H5M10 7l-5 5 5 5"/>',
    'addresses': '<rect x="4" y="3" width="16" height="18" rx="2"/><circle cx="12" cy="9" r="2.5"/><path d="M8 17c.4-2 2-3 4-3s3.6 1 4 3"/>',
    'channels': '<path d="M13 3 6 13h5l-1 8 8-11h-5z"/>',
    # Lucide "coins", adapted to this set's stroke width; see gui/icons/lucide-isc-license.txt.
    'coins': '<path d="M13.744 17.736a6 6 0 1 1-7.48-7.48"/><path d="M15 6h1v4"/><path d="m6.134 14.768.866-.5 2 3.464"/><circle cx="16" cy="8" r="6"/>',
    'contacts': '<circle cx="9" cy="9" r="3"/><path d="M3 20c.3-4 2.5-6 6-6s5.7 2 6 6M16 6a3 3 0 0 1 0 6m1 2c2.5.5 3.7 2.4 4 5"/>',
    'console': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="m7 9 3 3-3 3m6 0h4"/>',
    'settings': '<circle cx="12" cy="12" r="3"/><path d="M12 3v2m0 14v2M3 12h2m14 0h2M5.6 5.6l1.5 1.5m9.8 9.8 1.5 1.5m0-12.8-1.5 1.5M7.1 16.9l-1.5 1.5"/>',
    'notes': '<path d="M5 3h11l3 3v15H5zM15 3v4h4M8 11h8M8 15h8"/>',
}


def navigation_icon(name: str, palette: QPalette) -> QIcon:
    paths = _PATHS.get(name)
    if not paths:
        return QIcon()
    icon = QIcon()
    for mode, role in ((QIcon.Mode.Normal, QPalette.ColorRole.Text),
                       (QIcon.Mode.Selected, QPalette.ColorRole.HighlightedText)):
        color = palette.color(role).name()
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" '
               f'fill="none" stroke="{color}" stroke-width="1.7" '
               f'stroke-linecap="round" stroke-linejoin="round">{paths}</svg>')
        renderer = QSvgRenderer(QByteArray(svg.encode('utf-8')))
        pixmap = QPixmap(48, 48)
        pixmap.fill(Qt.GlobalColor.transparent)
        pixmap.setDevicePixelRatio(2)
        painter = QPainter(pixmap)
        renderer.render(painter, QRectF(0, 0, 24, 24))
        painter.end()
        icon.addPixmap(pixmap, mode)
    return icon


def electrum_mark(palette: QPalette) -> QPixmap:
    """Recolor the original Electrum logo while preserving its silhouette."""
    pixmap = QPixmap(48, 48)
    pixmap.fill(Qt.GlobalColor.transparent)
    renderer = QSvgRenderer(resource_path('gui', 'icons', 'electrum_darkblue.svg'))
    painter = QPainter(pixmap)
    renderer.render(painter, QRectF(0, 0, 48, 48))
    painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceIn)
    painter.fillRect(pixmap.rect(), palette.color(QPalette.ColorRole.Text))
    painter.end()
    pixmap.setDevicePixelRatio(2)
    return pixmap
