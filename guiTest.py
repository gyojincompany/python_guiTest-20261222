import sys
from PyQt5 import uic
from PyQt5.QtWidgets import *

form_class = uic.loadUiType("test2.ui")[0]
# Qt Designer로 만든 ui 파일을 불러오기

class MyTestApp(QMainWindow, form_class):
    def __init__(self):
        super().__init__()
        self.setupUi(self) # test.ui 연결
        self.setWindowTitle("ui 연습")
        self.helloBtn.clicked.connect(self.labelPrint)
        # 이벤트 핸들러를 helloBtn 버튼에 연결
        self.count = 0
        self.printBtn.clicked.connect(self.printConsole)
        self.initBtn.clicked.connect(self.initInput)

    # 이벤트 핸들러
    def labelPrint(self):
        self.count += 1
        self.helloLabel.setText(str(self.count))

    def printConsole(self):
        title = self.titleInput.text() # 사용자가 입력한 텍스트 가져오기
        print(title)
        self.contentInput.setText(title)

    def initInput(self):
        self.titleInput.clear()
        self.contentInput.clear()
        self.count = 0
        self.helloLabel.setText(str(self.count))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = MyTestApp()
    ex.show()
    sys.exit(app.exec_()) # 윈도우를 닫았을때 종료


