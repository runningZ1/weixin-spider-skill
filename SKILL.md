---
name: weixin-spider
description: 微信公众号文章爬取工具包，提供完整的工作流程、实用脚本和教程。支持单篇/批量爬取、内容分析和文章管理。
---

# Weixin-Spider Skill

微信公众号文章爬取工具包，基于 Selenium 和 Python 实现，提供完整的工作流程、实用脚本和详细教程。

## 快速开始

### 1分钟体验

```bash
cd "C:/Users/zijie/.claude/skills/weixin-spider"

# 爬取单篇文章
python scripts/crawl_article.py "https://mp.weixin.qq.com/s/YOUR_ARTICLE_URL"

# 查看结果
python scripts/view_articles.py list
```

## 项目结构

```
weixin-spider/
├── weixin_spider_simple.py       # 核心爬虫引擎
├── requirements.txt              # 项目依赖
├── README.md                     # 项目文档
├── workflows.md                  # 完整工作流指南
├── scripts/                      # 实用脚本集合
│   ├── crawl_article.py          # 单篇爬取
│   ├── batch_crawl.py            # 批量爬取
│   ├── analyze_articles.py       # 内容分析
│   └── view_articles.py          # 文章查看
├── articles/                     # 爬取的文章存储目录
└── references/                   # 参考文档
    ├── complete-guide.md
    ├── other.md
    └── index.md
```

## 核心功能

### 🎯 核心爬虫引擎

`weixin_spider_simple.py` - 完整的爬虫核心引擎

**特性:**
- ✅ 基于 Selenium WebDriver
- ✅ 支持 Chrome 浏览器自动化
- ✅ 自动下载文章图片
- ✅ 多格式保存 (JSON, TXT)
- ✅ 反爬虫机制处理
- ✅ 完整的错误处理

**直接使用:**

```python
from weixin_spider_simple import WeixinSpiderWithImages

spider = WeixinSpiderWithImages(
    headless=True,
    wait_time=10,
    download_images=True
)

article = spider.crawl_article_by_url('YOUR_URL')

if article:
    print(f"标题: {article.get('title')}")
    print(f"作者: {article.get('author')}")
    print(f"字数: {len(article.get('content', ''))}")

    # 保存到文件
    spider.save_article_to_file(article)

spider.close()
```

### 📜 实用脚本集合

#### 1. 单篇文章爬取 (`crawl_article.py`)

```bash
# 基本用法
python scripts/crawl_article.py "https://mp.weixin.qq.com/s/xxxxx"

# 不下载图片
python scripts/crawl_article.py "https://mp.weixin.qq.com/s/xxxxx" --no-images

# 显示浏览器窗口
python scripts/crawl_article.py "https://mp.weixin.qq.com/s/xxxxx" --no-headless

# 增加等待时间
python scripts/crawl_article.py "https://mp.weixin.qq.com/s/xxxxx" --wait 15
```

**输出:**
- ✅ JSON 格式完整数据
- ✅ TXT 格式纯文本
- ✅ 图片文件 (可选)
- ✅ 控制台实时反馈

#### 2. 批量文章爬取 (`batch_crawl.py`)

```bash
# 创建URL列表
cat > urls.txt << EOF
https://mp.weixin.qq.com/s/article1
https://mp.weixin.qq.com/s/article2
https://mp.weixin.qq.com/s/article3
EOF

# 批量爬取
python scripts/batch_crawl.py urls.txt

# 批量爬取（高级选项）
python scripts/batch_crawl.py urls.txt --no-images --delay 5
```

**特性:**
- 📊 自动生成详细报告
- ⏱️ 可配置爬取间隔
- 🔄 失败重试机制
- 📈 成功率统计
- 💾 详细日志记录

#### 3. 内容分析 (`analyze_articles.py`)

```bash
# 分析所有文章
python scripts/analyze_articles.py

# 分析指定目录
python scripts/analyze_articles.py /path/to/articles
```

**输出分析:**
- 📊 字数统计
- 🔑 关键词提取
- 🖼️ 图片统计
- 📈 高频词云
- 📋 完整报告 (JSON)

#### 4. 文章查看 (`view_articles.py`)

```bash
# 列出所有文章
python scripts/view_articles.py list

# 查看文章详情
python scripts/view_articles.py view "文章标题_20241215.json"
```

**功能:**
- 📄 文章列表浏览
- 📊 快速统计信息
- 📖 内容预览
- 🔍 搜索和筛选

### 📚 完整工作流指南

详见 `workflows.md` - 包含：

- 🚀 快速开始教程
- 📝 详细工作流示例
- ⚙️ 脚本参数详解
- 🔧 故障排查指南
- 💡 最佳实践建议
- 🎯 进阶用法示例

## 使用场景

### 场景1: 内容研究

```bash
# 1. 收集相关文章
python scripts/batch_crawl.py research_urls.txt --delay 3

# 2. 分析内容特点
python scripts/analyze_articles.py

# 3. 生成研究报告
cat article_analysis_*.json
```

### 场景2: 数据备份

```bash
# 批量备份喜欢的文章
python scripts/batch_crawl.py favorite_articles.txt

# 查看备份状态
python scripts/view_articles.py list
```

### 场景3: 竞品分析

```bash
# 爬取竞品文章
python scripts/batch_crawl.py competitor_articles.txt --no-images

# 分析关键词
python scripts/analyze_articles.py

# 对比分析结果
```

## 环境要求

- **Python**: 3.8+ (推荐 3.10+)
- **浏览器**: Chrome/Chromium
- **系统**: Windows/macOS/Linux

## 依赖包

```
selenium>=4.0.0          # 浏览器自动化
beautifulsoup4>=4.12.0   # HTML解析
webdriver-manager>=4.0.0 # ChromeDriver管理
Pillow>=10.0.0           # 图像处理
lxml>=4.9.0              # XML解析
```

## 配置选项

### 环境变量

| 变量 | 说明 | 默认值 |
|------|------|--------|
| HEADLESS | 无头模式 | true |
| WAIT_TIME | 等待时间 | 10秒 |
| DOWNLOAD_IMAGES | 下载图片 | true |
| ARTICLES_DIR | 文章目录 | articles/ |

### 脚本参数

每个脚本都支持 `--help` 查看详细参数：

```bash
python scripts/crawl_article.py --help
python scripts/batch_crawl.py --help
python scripts/analyze_articles.py --help
python scripts/view_articles.py --help
```

## 文件格式

### JSON 格式 (`*.json`)

```json
{
  "title": "文章标题",
  "author": "作者",
  "publish_time": "2024-12-15 12:00:00",
  "url": "原文链接",
  "content": "文章正文内容",
  "images": [
    {
      "url": "图片URL",
      "filename": "img_001.png",
      "alt": "图片描述",
      "download_success": true
    }
  ],
  "crawl_time": "2024-12-15 12:05:00"
}
```

### TXT 格式 (`*.txt`)

```
标题: 文章标题
作者: 作者
时间: 2024-12-15 12:00:00
链接: 原文链接

=== 正文内容 ===

这里是文章的正文内容...
```

## 故障排查

### 问题1: ChromeDriver 下载失败

**症状**: 报错 "chromedriver not found"

**解决方案**:
```bash
# 确保网络连接正常，程序会自动下载
# 或手动安装 webdriver-manager
pip install --upgrade webdriver-manager
```

### 问题2: 爬取失败

**症状**: 无法获取文章内容

**解决方案**:
```bash
# 1. 检查URL
python scripts/crawl_article.py "YOUR_URL" --no-headless

# 2. 增加等待时间
python scripts/crawl_article.py "YOUR_URL" --wait 15

# 3. 查看详细日志
python scripts/crawl_article.py "YOUR_URL" --no-headless --wait 15
```

### 问题3: 批量爬取中断

**症状**: 爬取过程中断

**解决方案**:
```bash
# 查看报告了解进度
cat batch_crawl_report_*.json

# 重新爬取失败的URL
python scripts/batch_crawl.py failed_urls.txt
```

### 问题4: 权限错误

**症状**: 无法保存文件

**解决方案**:
```bash
# 检查目录权限
ls -la articles/

# 创建目录
mkdir -p articles
```

## 最佳实践

### ✅ 推荐做法

1. **频率控制**: 批量爬取时使用 `--delay 3-5`
2. **分批处理**: 大规模爬取时分批进行
3. **定期清理**: 清理不需要的文章节省空间
4. **备份重要数据**: 定期备份分析报告
5. **查看日志**: 使用 `--no-headless` 调试问题

### ❌ 避免做法

1. **高频请求**: 不设置间隔的连续爬取
2. **大图库**: 大量下载高清图片
3. **并发爬取**: 同时运行多个爬虫实例
4. **忽略错误**: 不检查爬取失败的URL
5. **硬编码**: 在脚本中直接写死URL

## 进阶用法

### 自定义爬虫

```python
from weixin_spider_simple import WeixinSpiderWithImages

class CustomSpider(WeixinSpiderWithImages):
    def crawl_article_by_url(self, url):
        # 自定义爬取逻辑
        article = super().crawl_article_by_url(url)

        # 添加自定义处理
        if article:
            article['custom_field'] = '自定义数据'

        return article

# 使用
spider = CustomSpider(headless=True)
article = spider.crawl_article_by_url('YOUR_URL')
```

### 集成到其他项目

```python
# 在你的项目中
import sys
sys.path.append('path/to/weixin-spider')

from weixin_spider_simple import WeixinSpiderWithImages

# 集成使用
def my_research_tool(urls):
    spider = WeixinSpiderWithImages(download_images=False)

    results = []
    for url in urls:
        article = spider.crawl_article_by_url(url)
        if article:
            results.append({
                'title': article['title'],
                'summary': article['content'][:200]
            })

    spider.close()
    return results
```

## 实际案例

### 案例1: AI工具调研 (2025-12-05)

**URL**: https://mp.weixin.qq.com/s/9GSVBAhdjLWUdOhmnaHsKg

**结果**:
- ✅ 标题: Multi-Agent系统实战：如何用Python让AI成本降65%、效率提升10倍
- ✅ 内容: 44,395 字符
- ✅ 图片: 25 张
- ✅ 保存: JSON + TXT + 图片

**命令**:
```bash
cd "C:/Users/zijie/.claude/skills/weixin-spider"
python scripts/crawl_article.py "https://mp.weixin.qq.com/s/9GSVBAhdjLWUdOhmnaHsKg"
```

### 案例2: 批量技术文章收集

```bash
# 收集AI相关文章
cat > ai_articles.txt << EOF
https://mp.weixin.qq.com/s/xxx1
https://mp.weixin.qq.com/s/xxx2
https://mp.weixin.qq.com/s/xxx3
EOF

# 批量爬取
python scripts/batch_crawl.py ai_articles.txt --delay 3

# 分析关键词
python scripts/analyze_articles.py

# 查看结果
python scripts/view_articles.py list
```

## 合规声明

⚠️ **重要提醒**:

1. **仅供学习研究**: 本工具仅用于技术学习和研究
2. **遵守robots.txt**: 使用前请检查目标网站的爬虫协议
3. **尊重版权**: 爬取的内容版权归原作者所有
4. **频率控制**: 避免频繁请求，尊重服务器资源
5. **数据安全**: 妥善保管爬取的数据，不泄露隐私

## 更新日志

- **v1.0** - 基础爬虫功能
- **v1.1** - 添加图片下载支持
- **v2.0** - 重构为完整 Skill 项目
  - ✅ 新增 4 个实用脚本
  - ✅ 新增完整工作流指南
  - ✅ 新增内容分析功能
  - ✅ 优化错误处理和用户体验

## 参考资源

- **workflows.md** - 完整工作流和教程
- **complete-guide.md** - 详细使用指南
- **other.md** - 其他文档

## 技术支持

### 查看帮助

```bash
# 查看所有脚本帮助
python scripts/crawl_article.py --help
python scripts/batch_crawl.py --help
python scripts/analyze_articles.py --help
python scripts/view_articles.py --help
```

### 调试模式

```bash
# 使用显示模式调试
python scripts/crawl_article.py "YOUR_URL" --no-headless
```

### 常见问题

查看 `workflows.md` 中的"故障排查"章节获取更多解决方案。

---

**Skill版本**: 2.0
**最后更新**: 2025-12-15
**维护者**: Claude Code
