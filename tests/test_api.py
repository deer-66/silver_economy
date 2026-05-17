"""
银龄优选电商平台 - 源代码测试（不依赖浏览器）
测试 Vue 源代码中的关键功能和结构
"""
import pytest
import os


BASE_DIR = os.path.join(os.path.dirname(__file__), "..", "src")


class TestProjectStructure:
    def test_main_js_exists(self):
        path = os.path.join(BASE_DIR, "main.js")
        assert os.path.exists(path), "main.js 入口文件不存在"

    def test_app_vue_exists(self):
        path = os.path.join(BASE_DIR, "App.vue")
        assert os.path.exists(path), "App.vue 根组件不存在"

    def test_router_exists(self):
        path = os.path.join(BASE_DIR, "router", "index.js")
        assert os.path.exists(path), "路由配置文件不存在"

    def test_store_exists(self):
        path = os.path.join(BASE_DIR, "store", "index.js")
        assert os.path.exists(path), "状态管理文件不存在"

    def test_uni_mock_exists(self):
        path = os.path.join(BASE_DIR, "utils", "uni-mock.js")
        assert os.path.exists(path), "uni 适配层文件不存在"


class TestSearchFeature:
    def test_search_vue_exists(self):
        path = os.path.join(BASE_DIR, "views", "Search.vue")
        assert os.path.exists(path), "搜索页面不存在"

    def test_search_has_input(self):
        path = os.path.join(BASE_DIR, "views", "Search.vue")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "search-input" in content, "搜索页缺少输入框"

    def test_search_has_voice_button(self):
        path = os.path.join(BASE_DIR, "views", "Search.vue")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "voice-search-bar" in content, "搜索页缺少语音搜索按钮"
        assert "语音搜索" in content, "搜索页语音搜索文字缺失"

    def test_search_has_speech_recognition(self):
        path = os.path.join(BASE_DIR, "views", "Search.vue")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "SpeechRecognition" in content or "webkitSpeechRecognition" in content, "搜索页缺少语音识别 API"

    def test_search_has_speech_synthesis(self):
        path = os.path.join(BASE_DIR, "views", "Search.vue")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "speechSynthesis" in content, "搜索页缺少语音播报 API"

    def test_search_has_hot_keywords(self):
        path = os.path.join(BASE_DIR, "views", "Search.vue")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "血压计" in content, "搜索页热门搜索缺少血压计"
        assert "轮椅" in content or "智能" in content, "搜索页热门搜索关键词不足"


class TestVoiceBroadcast:
    def test_home_has_voice_button(self):
        path = os.path.join(BASE_DIR, "views", "Home.vue")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "voice-btn" in content, "首页缺少语音按钮"

    def test_voice_toggle_function(self):
        path = os.path.join(BASE_DIR, "views", "Home.vue")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "toggleVoice" in content, "首页缺少语音切换功能"

    def test_speech_synthesis_in_login(self):
        path = os.path.join(BASE_DIR, "views", "Login.vue")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "speechSynthesis" in content, "登录页缺少语音播报"

    def test_voice_rate_slow(self):
        path = os.path.join(BASE_DIR, "views", "Search.vue")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "rate" in content, "搜索页缺少语速设置"


class TestElderlyDesign:
    def test_large_font_in_home(self):
        path = os.path.join(BASE_DIR, "views", "Home.vue")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "font-size" in content, "首页缺少字体大小设置"

    def test_primary_color_theme(self):
        path = os.path.join(BASE_DIR, "views", "Home.vue")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "#E64D00" in content, "首页缺少橙色主题色"

    def test_big_button_size(self):
        path = os.path.join(BASE_DIR, "views", "Home.vue")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "height" in content, "首页按钮缺少高度设置"

    def test_router_has_search(self):
        path = os.path.join(BASE_DIR, "router", "index.js")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "/search" in content, "路由配置缺少搜索页"
        assert "Search" in content, "路由配置缺少 Search 组件导入"


class TestStore:
    def test_cart_functionality(self):
        path = os.path.join(BASE_DIR, "store", "index.js")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "addToCart" in content, "状态管理缺少加购功能"
        assert "removeFromCart" in content, "状态管理缺少移除购物车功能"

    def test_user_state(self):
        path = os.path.join(BASE_DIR, "store", "index.js")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "userInfo" in content, "状态管理缺少用户信息"
        assert "token" in content, "状态管理缺少 token"

    def test_elderly_mode(self):
        path = os.path.join(BASE_DIR, "store", "index.js")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "isElderlyMode" in content, "状态管理缺少长辈模式设置"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
