"""
银龄优选电商平台 - Python 效果演示
运行此脚本可直接在终端看到搜索功能和听到语音播报
"""
import time
import os


# 商品数据库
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


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def print_header():
    print("=" * 50)
    print("   银龄优选 - 适老化电商平台演示")
    print("=" * 50)
    print()


def search_products(keyword):
    if not keyword:
        return []
    results = [p for p in PRODUCTS if keyword in p["name"] or keyword in p["desc"]]
    return results


def print_products(products):
    if not products:
        print("  未找到相关商品")
        return

    for i, p in enumerate(products, 1):
        print(f"  {i}. {p['name']}")
        print(f"     描述: {p['desc']}")
        print(f"     价格: ¥{p['price']}")
        print()


def speak_text(text):
    print(f"  [语音播报] {text}")
    try:
        import pyttsx3
        engine = pyttsx3.init()
        engine.setProperty("rate", 150)
        engine.setProperty("volume", 1.0)
        engine.say(text)
        engine.runAndWait()
    except ImportError:
        print("  (安装 pyttsx3 可听到语音: pip install pyttsx3)")


def main_menu():
    clear_screen()
    print_header()

    while True:
        print("请选择功能:")
        print("  1. 搜索商品")
        print("  2. 查看热门推荐")
        print("  3. 语音播报演示")
        print("  4. 退出")
        print()

        choice = input("请输入选项 (1-4): ").strip()

        if choice == "1":
            clear_screen()
            print_header()
            keyword = input("请输入搜索关键词 (如: 血压计、轮椅、奶粉): ").strip()
            print()

            speak_text(f"正在搜索 {keyword}")
            print("  搜索中...")
            time.sleep(1)

            results = search_products(keyword)
            print(f"  找到 {len(results)} 件商品:")
            print()
            print_products(results)

            if results:
                speak_text(f"找到{len(results)}件商品")

            input("按回车继续...")
            clear_screen()
            print_header()

        elif choice == "2":
            clear_screen()
            print_header()
            print("  热门推荐商品:")
            print()

            hot_keywords = ["智能", "血压计", "轮椅", "奶粉"]
            for kw in hot_keywords:
                results = search_products(kw)
                print(f"  [{kw}] 相关商品:")
                for p in results[:2]:
                    print(f"    - {p['name']} (¥{p['price']})")
                print()

            speak_text("热门推荐已展示，请选择感兴趣的商品")
            input("按回车继续...")
            clear_screen()
            print_header()

        elif choice == "3":
            clear_screen()
            print_header()
            print("  语音播报功能演示:")
            print()

            demos = [
                "欢迎使用银龄优选电商平台",
                "您搜索的智能手环，共有3件商品",
                "智能健康手环Pro已加入购物车",
                "您的订单已提交，正在为您发货",
                "请注意休息，保持健康的生活方式",
            ]

            for text in demos:
                speak_text(text)
                time.sleep(1.5)
                print()

            print("  语音播报演示完成!")
            input("按回车继续...")
            clear_screen()
            print_header()

        elif choice == "4":
            speak_text("感谢使用银龄优选，祝您生活愉快")
            print()
            print("  感谢使用银龄优选，再见!")
            time.sleep(2)
            break

        else:
            print("  无效的选项，请重新输入")
            time.sleep(1)
            clear_screen()
            print_header()


if __name__ == "__main__":
    main_menu()
