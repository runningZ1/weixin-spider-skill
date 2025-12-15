# MCP微信公众号爬虫 - 完整指南

## 项目概述

基于 **FastMCP** 框架构建的微信公众号文章爬虫系统，让AI智能体能够直接访问和分析微信公众号内容。通过MCP (Model Context Protocol) 标准协议，实现AI智能体与Selenium爬虫的无缝集成。

**GitHub仓库**: https://github.com/ditingdapeng/MCPWeChatOfficialAccounts

## 核心特性

- 🤖 **FastMCP框架** - 基于FastMCP高级封装，简化MCP服务器开发
- 🕷️ **智能爬虫** - 使用Selenium自动化浏览器，支持动态内容抓取
- 🖼️ **图片处理** - 自动下载文章图片并转换为本地文件
- 📊 **内容分析** - 提供文章统计、关键词提取等分析功能
- 🔌 **标准协议** - 完全兼容MCP 1.0+规范，支持stdio通信
- 🎯 **AI集成** - 可与Claude Desktop、ChatGPT等AI智能体无缝集成
- 💻 **多种接口** - 提供Python API和交互式命令行界面

## 系统架构

### 核心组件

#### 1. FastMCP服务器 (`server.py`)
- 基于FastMCP框架的高级封装
- 提供3个核心工具：文章爬取、内容分析、统计信息
- 单例模式管理Selenium爬虫实例
- 完整的错误处理和参数验证

#### 2. MCP标准客户端 (`client.py`)
- 标准MCP协议客户端实现
- 异步通信和会话管理
- 交互式命令行界面
- Python API接口

#### 3. Selenium爬虫引擎 (`weixin_spider_simple.py`)
- Chrome浏览器自动化控制
- 反爬虫机制处理
- 图片下载和格式转换
- 多格式文件保存

## 快速开始

### 环境要求

- **Python**: 3.8+ (推荐 3.10+)
- **浏览器**: Chrome/Chromium (自动管理ChromeDriver)
- **系统**: macOS/Windows/Linux

### 安装步骤

```bash
# 1. 克隆项目
git clone https://github.com/ditingdapeng/MCPWeChatOfficialAccounts.git
cd MCPWeChatOfficialAccounts

# 2. 安装依赖
pip install -r requirements.txt
```

### 启动方式

#### 模块化启动（推荐）

```bash
# 启动MCP服务器
python -m mcp_weixin_spider

# 启动客户端演示
python -m mcp_weixin_spider.client
```

## MCP工具接口

### 配置示例

在 Claude Desktop 配置文件中添加：

```json
{
  "mcpServers": {
    "weixin_spider": {
      "command": "python",
      "args": [
        "本地路径/server.py"
      ],
      "env": {
        "ARTICLES_DIR": "articles",
        "DOWNLOAD_IMAGES": "true",
        "HEADLESS": "true",
        "WAIT_TIME": "10"
      }
    }
  }
}
```

### 可用工具

#### 1. crawl_weixin_article

爬取微信公众号文章内容和图片

**参数:**
- `url` (string, 必需): 微信公众号文章的URL链接
- `download_images` (boolean, 可选): 是否下载文章中的图片，默认为 true
- `custom_filename` (string, 可选): 自定义文件名

**返回:**
```json
{
  "status": "success",
  "message": "文章爬取成功",
  "article": {
    "title": "文章标题",
    "author": "作者",
    "publish_time": "发布时间",
    "url": "文章URL",
    "content_length": 12345,
    "images_count": 10,
    "crawl_time": "爬取时间"
  },
  "files_saved": {
    "json": true,
    "txt": true,
    "images": true
  }
}
```

**示例:**
```python
result = crawl_weixin_article(
    url="https://mp.weixin.qq.com/s/xxxx",
    download_images=True
)
```

#### 2. analyze_article_content

分析已爬取的文章内容，提取关键信息

**参数:**
- `article_data` (dict, 必需): 文章数据对象
- `analysis_type` (string, 可选): 分析类型
  - `summary`: 摘要分析
  - `keywords`: 关键词提取
  - `images`: 图片信息分析
  - `full`: 完整分析（默认）

**返回:**
```json
{
  "analysis_type": "full",
  "summary": {
    "title": "文章标题",
    "author": "作者",
    "publish_time": "发布时间",
    "content_preview": "内容预览...",
    "word_count": 5000,
    "paragraph_count": 50
  },
  "keywords": ["关键词1", "关键词2", "..."],
  "images_analysis": {
    "total_count": 10,
    "downloaded_count": 9,
    "failed_count": 1,
    "image_details": [...]
  }
}
```

#### 3. get_article_statistics

获取文章统计信息（字数、图片数量等）

**参数:**
- `article_data` (dict, 必需): 文章数据对象

**返回:**
```json
{
  "basic_info": {
    "title": "文章标题",
    "author": "作者",
    "publish_time": "发布时间",
    "crawl_time": "爬取时间"
  },
  "content_statistics": {
    "total_characters": 12345,
    "total_words": 5000,
    "paragraphs": 50,
    "lines": 200
  },
  "image_statistics": {
    "total_images": 10,
    "downloaded_successfully": 9,
    "download_failed": 1,
    "download_success_rate": "90.0%"
  }
}
```

## 使用场景

### 1. 内容研究与分析
- 批量爬取微信公众号文章
- 分析文章内容和结构
- 提取关键词和主题

### 2. AI智能体集成
- 让AI助手能够访问微信公众号内容
- 为AI提供实时的公众号文章数据
- 支持内容总结和分析

### 3. 数据归档
- 自动保存文章内容为JSON和TXT格式
- 下载并归档文章中的图片
- 构建本地文章库

## 高级配置

### 环境变量

- `ARTICLES_DIR`: 文章保存目录，默认为 "articles"
- `DOWNLOAD_IMAGES`: 是否下载图片，"true" 或 "false"
- `HEADLESS`: 是否使用无头浏览器模式，"true" 或 "false"
- `WAIT_TIME`: 页面加载等待时间（秒），默认为 10

### 自定义配置

在代码中可以自定义爬虫参数：

```python
spider = WeixinSpiderWithImages(
    headless=True,      # 无头模式
    wait_time=10,       # 等待时间
    download_images=True # 下载图片
)
```

## 注意事项

1. **网络要求**: 需要能够访问微信公众号平台
2. **浏览器**: 需要安装 Chrome 或 Chromium 浏览器
3. **反爬虫**: 建议合理设置爬取频率，避免被限制
4. **版权**: 爬取的内容仅供个人学习研究使用

## 故障排除

### 常见问题

**问题1: ChromeDriver 版本不匹配**
- 解决方案: 使用 webdriver-manager 自动管理驱动版本

**问题2: 页面加载超时**
- 解决方案: 增加 `WAIT_TIME` 环境变量的值

**问题3: 图片下载失败**
- 解决方案: 检查网络连接，确认图片URL可访问

## 开发与贡献

欢迎提交 Issue 和 Pull Request！

项目地址: https://github.com/ditingdapeng/MCPWeChatOfficialAccounts

## 许可证

MIT License
