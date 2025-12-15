# 微信公众号文章爬取工作流

本文档提供微信公众号文章爬取的完整工作流程和示例。

## 快速开始

### 1. 环境准备

```bash
# 进入项目目录
cd "C:/Users/zijie/.claude/skills/weixin-spider"

# 安装依赖
pip install -r requirements.txt
```

### 2. 单篇文章爬取

```bash
# 爬取单篇文章
python scripts/crawl_article.py "https://mp.weixin.qq.com/s/xxxxxxxxx"

# 不下载图片
python scripts/crawl_article.py "https://mp.weixin.qq.com/s/xxxxxxxxx" --no-images

# 显示浏览器窗口
python scripts/crawl_article.py "https://mp.weixin.qq.com/s/xxxxxxxxx" --no-headless
```

### 3. 批量爬取

```bash
# 创建URL列表文件
cat > urls.txt << EOF
https://mp.weixin.qq.com/s/article1
https://mp.weixin.qq.com/s/article2
https://mp.weixin.qq.com/s/article3
EOF

# 批量爬取
python scripts/batch_crawl.py urls.txt

# 批量爬取（无图片，间隔5秒）
python scripts/batch_crawl.py urls.txt --no-images --delay 5
```

### 4. 查看和下载的文章

```bash
# 列出所有文章
python scripts/view_articles.py list

# 查看文章详情
python scripts/view_articles.py view "文章标题_20241215_123456.json"
```

### 5. 内容分析

```bash
# 分析所有文章
python scripts/analyze_articles.py

# 分析指定目录
python scripts/analyze_articles.py /path/to/articles
```

## 工作流示例

### 示例1: 完整文章收集和分析

```bash
# 步骤1: 创建URL列表
echo "https://mp.weixin.qq.com/s/example1" > my_articles.txt
echo "https://mp.weixin.qq.com/s/example2" >> my_articles.txt
echo "https://mp.weixin.qq.com/s/example3" >> my_articles.txt

# 步骤2: 批量爬取
python scripts/batch_crawl.py my_articles.txt --delay 3

# 步骤3: 分析内容
python scripts/analyze_articles.py

# 步骤4: 查看分析报告
cat article_analysis_*.json
```

### 示例2: 快速单篇分析

```bash
# 爬取并分析单篇文章
python scripts/crawl_article.py "https://mp.weixin.qq.com/s/xxxxxxxxx"
python scripts/view_articles.py list
python scripts/analyze_articles.py
```

### 示例3: 大规模数据收集

```bash
# 创建分批URL列表
split -l 20 urls.txt batch_

# 逐批爬取
for file in batch_*; do
    echo "正在处理: $file"
    python scripts/batch_crawl.py "$file" --delay 5
    sleep 60  # 每批间隔1分钟
done

# 全部爬取完成后进行整体分析
python scripts/analyze_articles.py
```

## 脚本参数详解

### crawl_article.py (单篇爬取)

| 参数 | 说明 | 默认值 |
|------|------|--------|
| URL | 文章链接 | 必需 |
| --no-images | 不下载图片 | false |
| --headless | 无头模式 | true |
| --no-headless | 显示浏览器 | false |
| --wait N | 等待时间(秒) | 10 |

### batch_crawl.py (批量爬取)

| 参数 | 说明 | 默认值 |
|------|------|--------|
| URL文件 | 包含URL列表的文件 | 必需 |
| --no-images | 不下载图片 | false |
| --headless | 无头模式 | true |
| --no-headless | 显示浏览器 | false |
| --delay N | 爬取间隔(秒) | 2 |

### analyze_articles.py (内容分析)

| 参数 | 说明 | 默认值 |
|------|------|--------|
| 目录 | 文章存储目录 | articles/ |

### view_articles.py (查看文章)

| 命令 | 说明 | 示例 |
|------|------|------|
| list [目录] | 列出文章 | `python view_articles.py list` |
| view 文件名 | 查看详情 | `python view_articles.py view file.json` |

## 文件组织结构

爬取后的文件按以下结构组织：

```
articles/
├── 文章标题_20241215_123456/
│   ├── 文章标题_20241215_123456.json  # 完整数据
│   ├── 文章标题_20241215_123456.txt   # 纯文本
│   └── images/                        # 图片目录
│       ├── img_001.png
│       ├── img_002.png
│       └── ...
```

## 最佳实践

### 1. 频率控制
- 批量爬取时设置 `--delay` 参数（建议3-5秒）
- 避免过于频繁的请求
- 大规模爬取时分批进行

### 2. 图片下载
- 仅需要文本内容时使用 `--no-images`
- 图片会占用大量存储空间
- 可以通过分析报告查看图片下载情况

### 3. 错误处理
- 查看 `batch_crawl_report_*.json` 了解失败原因
- 网络问题导致的失败可以稍后重试
- 检查URL是否有效

### 4. 数据管理
- 定期清理不需要的文章
- 使用 `analyze_articles.py` 生成统计报告
- 备份重要的分析结果

## 故障排查

### 问题1: ChromeDriver 下载失败

**症状**: 报错 "chromedriver not found"

**解决方案**:
```bash
# 确保网络连接正常，程序会自动下载
# 或手动下载 ChromeDriver 并添加到 PATH
```

### 问题2: 爬取失败

**症状**: 无法获取文章内容

**解决方案**:
1. 检查URL是否正确
2. 增加等待时间: `--wait 15`
3. 使用显示模式: `--no-headless`
4. 检查网络连接

### 问题3: 批量爬取中断

**症状**: 爬取过程中断

**解决方案**:
1. 查看生成的报告文件了解进度
2. 创建新的URL列表（排除已成功的）
3. 重新运行批量爬取

### 问题4: 文件权限错误

**症状**: 无法保存文件

**解决方案**:
```bash
# 检查目录权限
ls -la articles/

# 创建目录
mkdir -p articles
```

## 注意事项

⚠️ **重要提醒**:
1. **合规使用**: 仅用于学习研究，遵守网站robots.txt协议
2. **频率控制**: 避免频繁请求，尊重服务器资源
3. **数据安全**: 妥善保管爬取的数据，不要泄露隐私信息
4. **版权尊重**: 尊重原作者的知识产权

## 进阶用法

### 自定义脚本

```python
from weixin_spider_simple import WeixinSpiderWithImages

# 创建自定义爬虫
spider = WeixinSpiderWithImages(
    headless=True,
    wait_time=10,
    download_images=True
)

# 爬取文章
article = spider.crawl_article_by_url('YOUR_URL')

# 自定义处理
if article:
    title = article['title']
    content = article['content']

    # 你的自定义逻辑
    print(f"标题: {title}")
    print(f"字数: {len(content)}")

# 关闭
spider.close()
```

### 集成到其他项目

```python
import sys
sys.path.append('path/to/weixin-spider')

from weixin_spider_simple import WeixinSpiderWithImages

# 在你的项目中使用
```

---

**更新时间**: 2025-12-15
**版本**: v2.0
