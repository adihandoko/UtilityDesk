from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QListWidget,
    QStackedWidget,
)

from ui.pages.dashboard import DashboardPage


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("UtilityDesk")
        self.resize(1200, 700)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout()
        central_widget.setLayout(main_layout)

        # Sidebar
        self.sidebar = QListWidget()
        self.sidebar.setFixedWidth(220)

        self.sidebar.addItems(
            [
                "Dashboard",
                "PDF Tools",
                "Image Tools",
                "File Tools",
                "Settings",
            ]
        )

        # Pages
        self.pages = QStackedWidget()

        self.pages.addWidget(DashboardPage())
        self.pages.addWidget(QWidget())
        self.pages.addWidget(QWidget())
        self.pages.addWidget(QWidget())
        self.pages.addWidget(QWidget())

        self.sidebar.currentRowChanged.connect(
            self.pages.setCurrentIndex
        )

        main_layout.addWidget(self.sidebar)
        main_layout.addWidget(self.pages)

        self.sidebar.setCurrentRow(0)

        self.apply_theme()

    def apply_theme(self):
        self.setStyleSheet("""
            QLabel#pageTitle {
                font-size: 24px;
                font-weight: bold;
                margin-bottom: 12px;
            }

            QFrame#toolCard {
                background: #27272a;
                border-radius: 12px;
                padding: 12px;
            }

            QFrame#toolCard:hover {
                border: 1px solid #2563eb;
            }

            QLabel#cardTitle {
                font-size: 18px;
                font-weight: bold;
            }
        """)