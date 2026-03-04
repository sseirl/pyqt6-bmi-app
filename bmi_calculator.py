import sys
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton
)
from PyQt6.QtCore import Qt


class BMICalculator(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("BMI Калькулятор")
        self.resize(420, 520)
        self.setStyleSheet("background-color: #f8f9fa;")

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout()
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(16)
        central.setLayout(layout)

        # Заголовок
        title = QLabel("BMI Калькулятор")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 22px; font-weight: bold; color: #333;")
        layout.addWidget(title)

        layout.addSpacing(20)

        # Вес
        row_w = QHBoxLayout()
        lbl_w = QLabel("Вес:")
        lbl_w.setFixedWidth(80)
        lbl_w.setStyleSheet("font-size: 16px; color: #444;")
        self.edit_w = QLineEdit()
        self.edit_w.setPlaceholderText("80")
        self.edit_w.setStyleSheet("""
            font-size: 17px;
            color: #111111;
            background-color: white;
            border: 1px solid #ccc;
            border-radius: 6px;
            padding: 8px 12px;
        """)
        unit_w = QLabel("кг")
        unit_w.setStyleSheet("font-size: 16px; color: #666;")
        row_w.addWidget(lbl_w)
        row_w.addWidget(self.edit_w)
        row_w.addWidget(unit_w)
        layout.addLayout(row_w)

        # Рост
        row_h = QHBoxLayout()
        lbl_h = QLabel("Рост:")
        lbl_h.setFixedWidth(80)
        lbl_h.setStyleSheet("font-size: 16px; color: #444;")
        self.edit_h = QLineEdit()
        self.edit_h.setPlaceholderText("175")
        self.edit_h.setStyleSheet("""
            font-size: 17px;
            color: #111111;
            background-color: white;
            border: 1px solid #ccc;
            border-radius: 6px;
            padding: 8px 12px;
        """)
        unit_h = QLabel("см")
        unit_h.setStyleSheet("font-size: 16px; color: #666;")
        row_h.addWidget(lbl_h)
        row_h.addWidget(self.edit_h)
        row_h.addWidget(unit_h)
        layout.addLayout(row_h)

        layout.addSpacing(20)

        # Кнопка
        btn = QPushButton("Рассчитать")
        btn.setStyleSheet("""
            font-size: 17px;
            font-weight: bold;
            color: white;
            background-color: #007bff;
            border: none;
            border-radius: 8px;
            padding: 12px;
        """)
        btn.clicked.connect(self.calculate)
        layout.addWidget(btn)

        layout.addSpacing(24)

        # Результат + категории внизу
        result_block = QWidget()
        result_block.setStyleSheet("""
            background: white;
            border-radius: 10px;
            border: 1px solid #e0e0e0;
            padding: 16px;
        """)
        result_layout = QVBoxLayout()
        result_layout.setSpacing(12)
        result_block.setLayout(result_layout)
        layout.addWidget(result_block)

        self.result = QLabel("Результат появится здесь")
        self.result.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.result.setStyleSheet("""
            font-size: 20px;
            font-weight: bold;
            min-height: 60px;
        """)
        result_layout.addWidget(self.result)

        # Полоса с диапазонами (маленький текст, компактно)
        categories = QHBoxLayout()
        categories.setSpacing(0)

        cats = [
            ("Недостаток", "< 18.5",  "#e67e22"),
            ("Норма",      "18.5–24.9", "#28a745"),
            ("Избыток",    "25–29.9",   "#fd7e14"),
            ("Ожирение",   "≥ 30",      "#dc3545"),
        ]

        for name, range_text, color in cats:
            item = QWidget()
            item_layout = QVBoxLayout()
            item_layout.setContentsMargins(6, 4, 6, 4)
            item_layout.setSpacing(2)
            item.setLayout(item_layout)

            lbl_name = QLabel(name)
            lbl_name.setStyleSheet(f"font-size: 11px; font-weight: bold; color: {color}; text-align: center;")
            lbl_range = QLabel(range_text)
            lbl_range.setStyleSheet("font-size: 10px; color: #555; text-align: center;")

            item_layout.addWidget(lbl_name)
            item_layout.addWidget(lbl_range)
            categories.addWidget(item, 1)

        result_layout.addLayout(categories)

        layout.addStretch()

    def calculate(self):
        try:
            kg = float(self.edit_w.text().replace(',', '.'))
            cm = float(self.edit_h.text().replace(',', '.'))
            m = cm / 100
            bmi = kg / (m * m)
            bmi = round(bmi, 1)

            if bmi < 18.5:
                cat = "Недостаточный вес"
                col = "#e67e22"
            elif bmi < 25:
                cat = "Нормальный"
                col = "#28a745"
            elif bmi < 30:
                cat = "Избыточный вес"
                col = "#fd7e14"
            else:
                cat = "Ожирение"
                col = "#dc3545"

            self.result.setText(f"BMI: {bmi} — {cat}")
            self.result.setStyleSheet(f"""
                font-size: 20px;
                font-weight: bold;
                min-height: 60px;
                color: {col};
            """)

        except:
            self.result.setText("Ошибка: введите числа")
            self.result.setStyleSheet("""
                font-size: 20px;
                color: #dc3545;
                min-height: 60px;
            """)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = BMICalculator()
    win.show()
    sys.exit(app.exec())