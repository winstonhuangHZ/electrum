"""Restrained visual tokens for the desktop wallet shell.

Colors are selected from the active application palette so the system can
switch appearance without changing the user's Electrum theme preference.
"""
from PyQt6.QtGui import QPalette
from electrum.util import resource_path


def wallet_stylesheet(palette: QPalette, *, force_dark=False) -> str:
    dark = force_dark or palette.color(QPalette.ColorRole.Window).lightness() < 128
    t = ({'sidebar': '#202023', 'surface': '#29292c', 'text': '#f0f0f1',
          'muted': '#aaaab0', 'border': '#45454a', 'hover': '#343438',
          'selected': '#453b2c', 'selected_text': '#f5d592', 'field': '#303034',
          'primary': '#e4b45a', 'primary_hover': '#efc779', 'primary_pressed': '#c99a46',
          'primary_text': '#211a0d', 'accent': '#e4b45a', 'balance': '#e4b45a',
          'slider_handle': '#f3d28e', 'slider_border': '#bd8e3f'} if dark else
         {'sidebar': '#f4f4f5', 'surface': '#ffffff', 'text': '#202023',
          'muted': '#747478', 'border': '#dddddf', 'hover': '#ececee',
          'selected': '#e5e5e8', 'selected_text': '#202023', 'field': '#ffffff',
          'primary': '#242426', 'primary_hover': '#3b3b3e', 'primary_pressed': '#111113',
          'primary_text': '#ffffff', 'accent': 'palette(highlight)', 'balance': '#202023',
          'slider_handle': '#ffffff', 'slider_border': '#888888'})
    arrow = resource_path('gui', 'icons', 'chevron-down.svg').replace('\\', '/').replace('"', '\\"')
    return '''
        QFrame#walletSidebar {{ background: {sidebar}; border: 0; border-right: 1px solid {border}; }}
        QScrollArea#walletNavigation, QWidget#navigationContent {{ background: transparent; border: 0; }}
        QToolButton#navigationButton {{ text-align: left; color: {text}; border: 1px solid transparent;
            border-radius: 5px; padding: 6px 9px; background: transparent; }}
        QToolButton#navigationButton:hover {{ background: {hover}; }}
        QToolButton#navigationButton:checked {{ background: {selected}; color: {selected_text}; font-weight: 600; }}
        QToolButton#navigationButton:focus {{ border-color: {accent}; }}
        QWidget#walletContent {{ background: {surface}; color: {text}; }}
        QScrollArea#walletFormScroll, QScrollArea#walletFormScroll QWidget#qt_scrollarea_viewport,
        QWidget#walletFormPage {{ background: {surface}; border: 0; }}
        QLabel#walletPageTitle {{ color: {text}; padding: 0; }}
        QLabel#secondaryText {{ color: {muted}; }}
        QLabel#walletBalance {{ color: {balance}; }}
        QToolButton#sidebarStatus {{ color: {muted}; background: transparent;
            border: 0; text-align: left; padding: 4px 18px; }}
        QToolButton#sidebarStatus:hover {{ background: {hover}; }}
        QToolButton#sidebarStatus:focus {{ border: 1px solid {accent}; }}
        QFrame#sectionDivider {{ color: {border}; background: {border}; max-height: 1px; border: 0; }}
        QFrame#emptyState {{ background: {sidebar}; border: 1px solid {border}; border-radius: 6px; }}
        QWidget#walletContent QLineEdit, QWidget#walletContent QTextEdit,
        QWidget#walletContent QComboBox {{ background: {field}; color: {text};
            border: 1px solid {border}; border-radius: 4px; padding: 5px 7px;
            selection-background-color: palette(highlight); selection-color: palette(highlighted-text); }}
        QWidget#walletContent QLineEdit:focus, QWidget#walletContent QTextEdit:focus,
        QWidget#walletContent QComboBox:focus {{ border-color: {accent}; }}
        QWidget#walletContent QComboBox::drop-down {{ border: 0; width: 24px; }}
        QWidget#walletContent QComboBox::down-arrow {{ image: url("{arrow}"); width: 12px; height: 12px; }}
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
        QWidget#walletContent QPushButton#primaryAction:hover {{ background: {primary_hover}; }}
        QWidget#walletContent QPushButton#primaryAction:pressed {{ background: {primary_pressed}; }}
        QWidget#walletContent QPushButton#primaryAction:disabled {{ background: {selected}; color: {muted}; border-color: {border}; }}
        QWidget#walletContent QSlider::groove:horizontal {{ height: 4px; background: {border}; border-radius: 2px; }}
        QWidget#walletContent QSlider::sub-page:horizontal {{ background: {accent}; border-radius: 2px; }}
        QWidget#walletContent QSlider::handle:horizontal {{ background: {slider_handle}; border: 1px solid {slider_border};
            width: 14px; margin: -6px 0; border-radius: 7px; }}
        QWidget#walletContent QTreeView, QWidget#walletContent QTableView {{
            background: {surface}; color: {text}; border: 0; outline: 0;
            alternate-background-color: {sidebar}; gridline-color: {border}; }}
        QWidget#walletContent QHeaderView::section {{ background: {surface}; color: {muted};
            padding: 6px; border: 0; border-bottom: 1px solid {border}; }}
        QWidget#walletContent QTabWidget::pane {{ border: 0; }}
    '''.format(arrow=arrow, **t)


def preferences_stylesheet(palette: QPalette, *, force_dark=False) -> str:
    dark = force_dark or palette.color(QPalette.ColorRole.Window).lightness() < 128
    surface, muted, selected, border, text, selected_text = (
        ('#29292c', '#aaaab0', '#453b2c', '#45454a', '#f0f0f1', '#f5d592') if dark else
        ('#ffffff', '#747478', '#e5e5e8', '#dddddf', '#202023', '#202023'))
    shared = wallet_stylesheet(palette, force_dark=force_dark).replace(
        'QWidget#walletContent', 'QDialog#preferencesDialog')
    return shared + '''
        QDialog#preferencesDialog QTabWidget::pane {{ border: 0; background: {surface}; }}
        QDialog#preferencesDialog QTabBar::tab {{ background: transparent; color: {muted};
            padding: 7px 12px; border: 0; border-radius: 4px; }}
        QDialog#preferencesDialog QTabBar::tab:selected {{ background: {selected}; color: {selected_text}; font-weight: 600; }}
        QDialog#preferencesDialog QTabBar::tab:hover:!selected {{ color: {text}; }}
        QDialog#preferencesDialog QComboBox::drop-down {{ border: 0; width: 22px; }}
        QDialog#preferencesDialog QTabBar {{ border-bottom: 1px solid {border}; }}
    '''.format(surface=surface, muted=muted, selected=selected, border=border, text=text, selected_text=selected_text)


def transaction_stylesheet(palette: QPalette, *, force_dark=False) -> str:
    return preferences_stylesheet(palette, force_dark=force_dark).replace(
        'preferencesDialog', 'transactionDialog')
