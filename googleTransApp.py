import sys
from PyQt5 import uic
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import *
import asyncio

import googletrans # 구글 번역 라이브러리
from googletrans import Translator

form_class = uic.loadUiType("ui/google_trans.ui")[0]
# Qt Designer 로 만든 ui 파일 불러오기

class GoogleTransApp(QMainWindow, form_class):
    def __init__(self):
        super().__init__()
        self.setupUi(self) # 만들어 놓은 ui를 연결
        self.setWindowTitle("구글 한줄 번역기") # 프로그램 윈도우 제목
        self.setWindowIcon(QIcon("img/google.png")) # 윈도우 아이콘 이미지 설정
        self.statusBar().showMessage("Google Trans Application VER 1.0.0") # 상태표시줄
        self.transBtn.clicked.connect(self.translate) # 이벤트 핸들러와 버튼 연결
        self.trans = googletrans.Translator()

    def translate(self):
        # 사용자가 입력한 문자열 가져오기
        kor_txt = self.kor_input.text()

        # 번역 결과 튜플
        trans_result = asyncio.run(self.translate_text(kor_txt))

        self.eng_output.setText(trans_result[0])
        self.jpa_output.setText(trans_result[1])
        self.chn_output.setText(trans_result[2])

    async def translate_text(self, kor_txt):
        result1 = await self.trans.translate(kor_txt, dest="en")
        result2 = await self.trans.translate(kor_txt, dest="ja")
        result3 = await self.trans.translate(kor_txt, dest="zh-cn")

        return (result1.text, result2.text, result3.text)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = GoogleTransApp()
    ex.show()
    sys.exit(app.exec_())  # 윈도우를 닫았을때 종료


