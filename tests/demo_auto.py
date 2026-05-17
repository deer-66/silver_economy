"""
银龄优选电商平台 - Python 自动演示
运行此脚本即可看到搜索和语音播报效果
"""
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import time


PRODUCTS = [
    {"id": 1, "name": "智能健康手环Pro", "desc": "心率血压血氧三合一监测", "price": 299},
    {"id": 2, "name": "老年人营养奶粉", "desc": "高钙低糖补充钙质", "price": 168},
    {"id": 3, "name": "智能跌倒检测器", "desc": "意外跌倒自动报警", "price": 399},
    {"id": 4, "name": "便携式制氧机", "desc": "居家氧疗专用设备", "price": 1299},
    {"id": 5, "name": "氨糖软骨素", "desc": "关节养护增强骨骼", "price": 228},
    {"id": 6, "name": "燕窝滋补礼盒", "desc": "高端滋补品送礼首选", "price": 668},
    {"id": 7, "name": "西洋参含片", "desc": "补气养阴清热生津", "price": 168},
    {"id": 8, "name": "蜂蜜柚子茶", "desc": "润喉止咳天然蜂蜜", "price": 68},
    {"id": 9, "name": "智能血压计", "desc": "精准测量语音播报", "price": 199},
    {"id": 10, "name": "智能血糖仪", "desc": "免调纸精准测量", "price": 168},
    {"id": 11, "name": "智能体温计", "desc": "红外测温快速精准", "price": 89},
    {"id": 12, "name": "智能心电仪", "desc": "实时监测心脏健康", "price": 599},
    {"id": 13, "name": "防滑沐浴椅", "desc": "浴室安全折叠座椅", "price": 168},
    {"id": 14, "name": "床边扶手架", "desc": "起身助力安全护栏", "price": 288},
    {"id": 15, "name": "电动轮椅", "desc": "轻便折叠智能遥控", "price": 2999},
    {"id": 16, "name": "助行器", "desc": "四脚稳固折叠便携", "price": 399},
]


def speak(text):
    print(f"\n  【语音播报】{text}")
    time.sleep(1.5)


def search(keyword):
    return [p for p in PRODUCTS if keyword in p["name"] or keyword in p["desc"]]


def main():
    print("\n" + "=" * 50)
    print("   银龄优选 - 适老化电商平台 自动演示")
    print("=" * 50)
    speak("欢迎使用银龄优选电商平台")

    keywords = ["血压计", "轮椅", "智能"]
    for kw in keywords:
        print("\n" + "-" * 50)
        print(f"  搜索关键词: '{kw}'")
        print("-" * 50)
        results = search(kw)
        print(f"\n  找到 {len(results)} 件商品:")
        for p in results:
            print(f"    - {p['name']}  ¥{p['price']}")
        speak(f"搜索{kw}，找到{len(results)}件商品")

    print("\n" + "-" * 50)
    print("  加入购物车")
    print("-" * 50)
    item = PRODUCTS[0]
    print(f"\n  已加入购物车: {item['name']}  ¥{item['price']}")
    speak(f"{item['name']}已加入购物车")

    print("\n" + "-" * 50)
    print("  健康数据提醒")
    print("-" * 50)
    print("\n    步数: 6850步  心率: 72  血压: 128/85  睡眠: 7.5h")
    speak("今日步数6850步，心率72，血压128比85，睡眠7.5小时，身体状况良好")

    print("\n" + "=" * 50)
    speak("演示结束，感谢使用银龄优选")
    print("  演示完成!")
    print("=" * 50)


if __name__ == "__main__":
    main()
