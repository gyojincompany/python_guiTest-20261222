import asyncio

import googletrans # 4.0.2

# 구글 번역 객체
trans = googletrans.Translator(
            service_urls=["translate.googleapis.com"]
        )

result1 = asyncio.run(trans.translate("안녕", dest="en"))
result2 = asyncio.run(trans.translate("안녕", dest="ja"))
result3 = asyncio.run(trans.translate("안녕", dest="zh-cn"))

print(result1.text)
print(result2.text)
print(result3.text)


async def translate_text():
    result1 = await trans.translate("나는 한국인입니다.", dest="en")
    result2 = await trans.translate("나는 한국인입니다.", dest="ja")
    result3 = await trans.translate("나는 한국인입니다.", dest="zh-cn")

    print(result1.text)
    print(result2.text)
    print(result3.text)

asyncio.run(translate_text())

# print(googletrans.LANGUAGES)
