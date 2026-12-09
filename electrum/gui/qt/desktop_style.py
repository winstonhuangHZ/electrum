"""Restrained visual tokens for the desktop wallet shell.

Colors are selected from the active application palette so the system can
switch appearance without changing the user's Electrum theme preference.
"""
from PyQt6.QtGui import QPalette


def wallet_stylesheet(palette: QPalette, *, force_dark=False) -> str:
    dark = force_dark or palette.color(QPalette.ColorRole.Window).lightness() < 128
    t = ({'sidebar': '#202023', 'surface': '#29292c', 'text': '#f0f0f1',
          'muted': '#aaaab0', 'border': '#45454a', 'hover': '#343438',
          'selected': '#414146', 'field': '#303034', 'primary': '#eeeeef',
          'primary_text': '#202023'} if dark else
         {'sidebar': '#f4f4f5', 'surface': '#ffffff', 'text': '#202023',
          'muted': '#747478', 'border': '#dddddf', 'hover': '#ececee',
          'selected': '#e5e5e8', 'field': '#ffffff', 'primary': '#242426',
          'primary_text': '#ffffff'})
    return '''
        QFrame#walletSidebar {{ background: {sidebar}; border: 0; border-right: 1px solid {border}; }}
        QScrollArea#walletNavigation, QWidget#navigationContent {{ background: transparent; border: 0; }}
        QToolButton#navigationButton {{ text-align: left; color: {text}; border: 1px solid transparent;
            border-radius: 5px; padding: 6px 9px; background: transparent; }}
        QToolButton#navigationButton:hover {{ background: {hover}; }}
        QToolButton#navigationButton:checked {{ background: {selected}; font-weight: 600; }}
        QToolButton#navigationButton:focus {{ border-color: palette(highlight); }}
        QWidget#walletContent {{ background: {surface}; color: {text}; }}
        QScrollArea#walletFormScroll, QScrollArea#walletFormScroll QWidget#qt_scrollarea_viewport,
        QWidget#walletFormPage {{ background: {surface}; border: 0; }}
        QLabel#walletPageTitle {{ color: {text}; padding: 0; }}
        QLabel#secondaryText {{ color: {muted}; }}
        QToolButton#sidebarStatus {{ color: {muted}; background: transparent;
            border: 0; text-align: left; padding: 4px 18px; }}
        QToolButton#sidebarStatus:hover {{ background: {hover}; }}
        QToolButton#sidebarStatus:focus {{ border: 1px solid palette(highlight); }}
        QFrame#sectionDivider {{ color: {border}; background: {border}; max-height: 1px; border: 0; }}
        QFrame#emptyState {{ background: {sidebar}; border: 1px solid {border}; border-radius: 6px; }}
        QWidget#walletContent QLineEdit, QWidget#walletContent QTextEdit,
        QWidget#walletContent QComboBox {{ background: {field}; color: {text};
            border: 1px solid {border}; border-radius: 4px; padding: 5px 7px;
            selection-background-color: palette(highlight); selection-color: palette(highlighted-text); }}
        QWidget#walletContent QLineEdit:focus, QWidget#walletContent QTextEdit:focus,
        QWidget#walletContent QComboBox:focus {{ border-color: palette(highlight); }}
        QWidget#walletContent QPushButton {{ background: {field}; color: {text};
            border: 1px solid {border}; border-radius: 5px; padding: 6px 12px; }}
        QWidget#walletContent QPushButton:hover {{ background: {hover}; }}
        QWidget#walletContent QPushButton:pressed {{ background: {selected}; }}
        QWidget#walletContent QPushButton:disabled {{ color: {muted}; background: {sidebar}; }}
        QWidget#walletContent QToolButton {{ background: {field}; color: {text};
            border: 1px solid {border}; border-radius: 4px; padding: 4px 8px; }}
        QWidget#walletContent QToolButton:hover {{ background: {hover}; }}
        QToolButton#walletTools::menu-indicator {{ image: none; width: 0; }}
        QWidget#walletContent QPushButton#primaryAction {{ background: {primary}; color: {primary_text}; border-color: {primary}; }}
        QWidget#walletContent QPushButton#primaryAction:disabled {{ background: {selected}; color: {muted}; border-color: {border}; }}
        QWidget#walletContent QTreeView, QWidget#walletContent QTableView {{
            background: {surface}; color: {text}; border: 0; outline: 0;
            alternate-background-color: {sidebar}; gridline-color: {border}; }}
        QWidget#walletContent QHeaderView::section {{ background: {surface}; color: {muted};
            padding: 6px; border: 0; border-bottom: 1px solid {border}; }}
        QWidget#walletContent QTabWidget::pane {{ border: 0; }}
    '''.format(**t)
