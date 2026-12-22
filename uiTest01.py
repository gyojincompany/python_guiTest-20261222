import sys
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QPushButton,
    QMainWindow,
    QDesktopWidget,
    QLabel,
    QVBoxLayout,
)
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import QCoreApplication, Qt, QDateTime, QDate


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.date = QDate.currentDate()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("나의 첫 번째 프로그램") # 윈도우 앱의 제목
        self.setWindowIcon(QIcon("new.png"))
        # self.move(200,200) # 프로그램 창이 나타날때 시작되는 위치
        self.resize(400,600) # 프로그램 창의 크기
        btn = QPushButton("종료", self)
        btn.setToolTip("윈도우가 종료 됩니다.")
        btn.move(50,50)
        btn.clicked.connect(QCoreApplication.instance().quit)
        # 윈도우 창 종료
        self.statusBar().showMessage(self.date.toString(Qt.DefaultLocaleLongDate))
        self.center()
        lebel_red = QLabel("빨간색 텍스트")
        vbox = QVBoxLayout()
        vbox.addWidget(lebel_red)
        self.setLayout(vbox)
        self.show()

    def center(self):
        qr = self.frameGeometry()
        cp = QDesktopWidget().availableGeometry().center()
        qr.moveCenter(cp)
        self.move(qr.topLeft())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = MyApp()
    sys.exit(app.exec_()) # 윈도우를 닫았을때 종료

