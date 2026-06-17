from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout


class ToolCard(QFrame):
    def __init__(self, title, description):
        super().__init__()

        self.setObjectName("toolCard")

        layout = QVBoxLayout(self)

        title_label = QLabel(title)
        title_label.setObjectName("cardTitle")

        desc_label = QLabel(description)
        desc_label.setWordWrap(True)

        layout.addWidget(title_label)
        layout.addWidget(desc_label)

        layout.addStretch()

        self.setMinimumHeight(140)

    def mousePressEvent(self, event):
        print("Clicked:", self.findChild(QLabel).text())