import sys
import time
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                               QLineEdit, QPushButton, QLabel, QCheckBox, QFrame)
from PySide6.QtGui import QMouseEvent, QFont, QPalette

# This class represents a single task in your list (REWRITTEN)
class TaskWidget(QWidget):
    def __init__(self, task_text, parent=None):
        super().__init__(parent)
        self.task_text = task_text
        self.start_time = None

        # --- Widgets ---
        self.start_checkbox = QCheckBox()
        self.complete_checkbox = QCheckBox()
        self.task_label = QLabel(self.task_text)
        self.time_label = QLabel("")

        # --- Styling ---
        self.task_label.setFont(QFont("Segoe UI", 10))
        self.time_label.setFont(QFont("Segoe UI", 8, QFont.Bold))

        # --- Layout ---
        layout = QHBoxLayout(self)
        layout.setContentsMargins(5, 5, 5, 5)
        layout.setSpacing(10)
        layout.addWidget(self.start_checkbox)
        layout.addWidget(self.task_label)
        layout.addStretch()
        layout.addWidget(self.time_label)
        layout.addWidget(self.complete_checkbox)
        
        # --- Connections (Using a more robust signal) ---
        self.start_checkbox.toggled.connect(self.handle_start)
        self.complete_checkbox.toggled.connect(self.handle_complete)
    
    def handle_start(self, checked):
        if checked:
            self.start_time = time.time()
            self.time_label.setText("Running...")
            self.time_label.setStyleSheet("color: #f39c12;") # Orange
            self.start_checkbox.setEnabled(False)

    def handle_complete(self, checked):
        if checked and self.start_time is not None:
            # Calculate time
            end_time = time.time()
            time_taken = end_time - self.start_time
            time_str = f"{time_taken:.1f}s" if time_taken < 60 else f"{int(time_taken//60)}m {int(time_taken%60)}s"
            
            # Update labels
            self.time_label.setText(f"({time_str})")
            self.time_label.setStyleSheet("color: #2ecc71;") # Green

            # Apply strikethrough and green color to task text
            font = self.task_label.font()
            font.setStrikeOut(True)
            self.task_label.setFont(font)
            
            palette = self.task_label.palette()
            palette.setColor(QPalette.WindowText, Qt.green)
            self.task_label.setPalette(palette)

            # Disable the checkbox
            self.complete_checkbox.setEnabled(False)

# This is the main application window (No changes here)
class FloatingTodoApp(QWidget):
    def __init__(self):
        super().__init__()
        self.old_pos = None
        self.init_ui()

    def init_ui(self):
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setWindowOpacity(0.7)
        
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(5, 5, 5, 5)
        
        container = QFrame(self)
        container.setObjectName("container")
        container.setStyleSheet("""
            #container { background-color: #2c3e50; border-radius: 8px; border: 1px solid #7f8c8d; }
        """)
        self.main_layout.addWidget(container)
        
        content_layout = QVBoxLayout(container)
        content_layout.setSpacing(5)
        
        input_layout = QHBoxLayout()
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Enter a new task...")
        self.task_input.setStyleSheet("QLineEdit { background-color: #34495e; color: #ecf0f1; border: 1px solid #7f8c8d; border-radius: 4px; padding: 5px; }")
        
        self.add_button = QPushButton("Add")
        self.add_button.setStyleSheet("QPushButton { background-color: #2980b9; color: white; border: none; border-radius: 4px; padding: 5px 10px; } QPushButton:hover { background-color: #3498db; }")
        
        input_layout.addWidget(self.task_input)
        input_layout.addWidget(self.add_button)

        self.task_list_layout = QVBoxLayout()
        self.task_list_layout.addStretch()

        content_layout.addLayout(input_layout)
        content_layout.addLayout(self.task_list_layout)

        self.add_button.clicked.connect(self.add_task)
        self.task_input.returnPressed.connect(self.add_task)

        self.resize(350, 200)
        self.setWindowTitle("Floating To-Do")

    def add_task(self):
        task_text = self.task_input.text().strip()
        if task_text:
            task_widget = TaskWidget(task_text)
            self.task_list_layout.insertWidget(0, task_widget)
            self.task_input.clear()

    def mousePressEvent(self, event: QMouseEvent):
        if event.button() == Qt.LeftButton:
            self.old_pos = event.globalPosition().toPoint()

    def mouseMoveEvent(self, event: QMouseEvent):
        if self.old_pos:
            delta = event.globalPosition().toPoint() - self.old_pos
            self.move(self.x() + delta.x(), self.y() + delta.y())
            self.old_pos = event.globalPosition().toPoint()

    def mouseReleaseEvent(self, event: QMouseEvent):
        self.old_pos = None

if __name__ == '__main__':
    app = QApplication(sys.argv)
    todo_app = FloatingTodoApp()
    todo_app.show()
    sys.exit(app.exec())