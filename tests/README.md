# 银龄优选电商平台 - 自动化测试

使用 Python + Selenium + pytest 编写的自动化测试框架，用于测试银龄优选适老化电商平台的核心功能。

## 测试覆盖范围

| 测试模块 | 文件 | 测试内容 |
|---------|------|---------|
| 搜索功能 | `test_search.py` | 关键词搜索、热门搜索、搜索历史、空结果 |
| 语音播报 | `test_voice.py` | 语音搜索按钮、Web Speech API 可用性 |
| 用户流程 | `test_user_flow.py` | 首页加载、商品展示、页面导航 |
| 适老化设计 | `test_elderly_friendly.py` | 大字体、大按钮、高对比度、语音按钮 |

## 环境准备

```bash
# 1. 安装 Python 依赖
cd tests
pip install -r requirements.txt

# 2. 确保前端开发服务器正在运行
cd ..
npm run dev

# 3. 运行所有测试
cd tests
pytest -v

# 4. 运行单个测试文件
pytest test_search.py -v

# 5. 运行单个测试用例
pytest test_search.py::TestSearch::test_search_by_keyword -v

# 6. 生成 HTML 测试报告
pytest -v --html=report.html
```

## 测试配置

- **浏览器**: Chrome (无头模式)
- **基础 URL**: `http://localhost:3002`
- **隐式等待**: 5 秒
- **显式等待**: 10 秒

## 注意事项

1. 运行测试前，确保前端开发服务器已启动
2. 首次运行会自动下载 ChromeDriver
3. 测试使用无头模式，如需查看浏览器界面，可在 `conftest.py` 中注释掉 `--headless` 选项
4. 语音识别功能需要 Chrome 浏览器支持
