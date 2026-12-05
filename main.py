import sys
from datetime import date , timedelta
import calendar
from PySide6.QtCore import Qt 
from PySide6.QtWidgets import (
    QVBoxLayout , 
    QWidget , 
    QLabel , 
    QApplication , 
    QMainWindow , 
    QGridLayout , 
    QPushButton,
    QSizePolicy,
    QVBoxLayout,
    QHBoxLayout,
)

class MonthMatrix():
    @staticmethod
    def getMonthMatrix(entered_year : int , entered_month : int , fill_value = None):

        current = date(year , month , 1) # get first day of month
        week = [fill_value] * current.weekday # fill the week with empty blocks that are days from the previous month
        month_matrix = []

        while(current.month == month):
            week.append(current)
            
            if(len(week) == 7):
                month_matrix.append(week)
                week = []
            current += timedelta(days=1)

        if week :
            week.extend([fill_value] * (7 - len(week)))
            matrix.append(week)
        
        return month_matrix


class CalendarGrid(QWidget):

    def __init__(self , rows : int = 6 , cols : int = 7):
        super().__init__()

        self.rows = rows
        self.cols = cols
        self.buttons = []

        self.resize(300, 200)
        self.grid_layout = QGridLayout(self)
        self.setup_grid()

    def setup_grid(self):
        days_week = ["Mon" , "Tue" , "Wed" , "Thu" , "Fri" , "Sut" , "Sun"]

        for col , day_name in enumerate(days_week):
            label = QLabel(day_name)
            label.setAlignment(Qt.AlignCenter)
            self.grid_layout.addWidget(label , 0 , col)


        for row in range(self.rows):
            row_buttons = []
            for col in range(self.cols):
                butt = QPushButton("")
                butt.setSizePolicy(QSizePolicy.Expanding , QSizePolicy.Expanding)
                self.grid_layout.addWidget(butt  , row + 1 , col)
                row_buttons.append(butt)
            self.buttons.append(row_buttons)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Calendar")
        self.resize(500 , 400)

        self.grid = CalendarGrid()
        self.setCentralWidget(self.grid)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    main_window = MainWindow()
    main_window.show()
    sys.exit(app.exec())


# variable -- если одно слово
# vari_able -- если больше
# newFunction -- функции где больше одного слова
# Function -- если одно слово
# ClassName -- названия классов
# CONST -- названия констант
