from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QGridLayout,
)

from ui.components.tool_card import ToolCard


class DashboardPage(QWidget):
    def __init__(self):
        super().__init__()

        root = QVBoxLayout(self)

        title = QLabel("Dashboard")
        title.setObjectName("pageTitle")

        root.addWidget(title)

        grid = QGridLayout()

        grid.addWidget(
            ToolCard(
                "PDF Tools",
                "Compress, merge and split PDF files"
            ),
            0,
            0,
        )

        grid.addWidget(
            ToolCard(
                "Image Tools",
                "Compress and resize images"
            ),
            0,
            1,
        )

        grid.addWidget(
            ToolCard(
                "File Tools",
                "Rename and archive files"
            ),
            1,
            0,
        )

        grid.addWidget(
            ToolCard(
                "Settings",
                "Configure UtilityDesk"
            ),
            1,
            1,
        )

        root.addLayout(grid)
        root.addStretch()