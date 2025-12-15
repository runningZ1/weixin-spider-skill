#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文章查看工具
快速查看已爬取文章的内容和统计信息
"""

import os
import sys
import json
from pathlib import Path

def list_articles(directory):
    """列出目录下的所有文章"""
    articles_dir = Path(directory)
    if not articles_dir.exists():
        return []

    json_files = list(articles_dir.glob('**/*.json'))
    articles = []

    for json_file in json_files:
        try:
            with open(json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                articles.append({
                    'file': json_file,
                    'name': json_file.name,
                    'title': data.get('title', 'N/A'),
                    'author': data.get('author', 'N/A'),
                    'publish_time': data.get('publish_time', 'N/A'),
                    'crawl_time': data.get('crawl_time', 'N/A'),
                    'content_length': len(data.get('content', '')),
                    'image_count': len(data.get('images', []))
                })
        except Exception as e:
            print(f"⚠️  读取失败 {json_file.name}: {e}")

    return sorted(articles, key=lambda x: x['crawl_time'], reverse=True)

def view_article(file_path):
    """查看单篇文章详情"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        print("\n" + "=" * 80)
        print(f"📄 {data.get('title', 'N/A')}")
        print("=" * 80)
        print(f"👤 作者: {data.get('author', 'N/A')}")
        print(f"⏰ 发布时间: {data.get('publish_time', 'N/A')}")
        print(f"📅 爬取时间: {data.get('crawl_time', 'N/A')}")
        print(f"🔗 链接: {data.get('url', 'N/A')}")
        print("-" * 80)
        print(f"📊 统计信息:")
        print(f"   字数: {len(data.get('content', '')):,} 字符")
        print(f"   段落: {len(data.get('content', '').split('\\n\\n')) if data.get('content') else 0}")
        print(f"   图片: {len(data.get('images', []))} 张")
        print("-" * 80)
        print(f"📝 内容预览:")
        print("-" * 80)
        content = data.get('content', '')
        preview = content[:1000] + '...' if len(content) > 1000 else content
        print(preview)
        print("=" * 80)

        return True

    except Exception as e:
        print(f"❌ 查看失败: {e}")
        return False

def main():
    """主函数"""
    print("=" * 60)
    print("微信公众号文章查看工具")
    print("=" * 60)

    # 默认文章目录
    default_dir = os.path.join(os.path.dirname(__file__), '..', 'articles')

    if len(sys.argv) < 2:
        directory = default_dir
        print(f"\n📂 使用默认目录: {directory}")

        articles = list_articles(directory)

        if not articles:
            print(f"❌ 目录下没有文章文件: {directory}")
            print("\n💡 使用方法:")
            print("  python view_articles.py <命令> [参数]")
            print("\n📋 命令:")
            print("  list [目录]     - 列出所有文章")
            print("  view <文件名>   - 查看文章详情")
            print("\n📝 示例:")
            print("  python view_articles.py list")
            print("  python view_articles.py view article_title_20241215.json")
            return

        print(f"\n📄 找到 {len(articles)} 篇文章:")
        print("-" * 60)
        print(f"{'序号':<4} {'标题':<40} {'作者':<15} {'字数':<10} {'图片':<6}")
        print("-" * 60)

        for i, article in enumerate(articles, 1):
            title = article['title'][:37] + '...' if len(article['title']) > 40 else article['title']
            author = article['author'][:12] if len(article['author']) <= 15 else article['author'][:12] + '...'
            print(f"{i:<4} {title:<40} {author:<15} {article['content_length']:<10,} {article['image_count']:<6}")

        print("-" * 60)
        print(f"\n💡 查看详情: python view_articles.py view <文件名>")
        return

    command = sys.argv[1].lower()

    if command == 'list':
        if len(sys.argv) > 2:
            directory = sys.argv[2]
        else:
            directory = default_dir

        articles = list_articles(directory)

        if not articles:
            print(f"❌ 目录下没有文章文件: {directory}")
            return

        print(f"\n📄 找到 {len(articles)} 篇文章:")
        print("-" * 80)
        print(f"{'文件名':<50} {'标题':<40} {'字数':<10}")
        print("-" * 80)

        for article in articles:
            title = article['title'][:37] + '...' if len(article['title']) > 40 else article['title']
            filename = article['name'][:47] + '...' if len(article['name']) > 50 else article['name']
            print(f"{filename:<50} {title:<40} {article['content_length']:<10,}")

    elif command == 'view':
        if len(sys.argv) < 3:
            print("❌ 请指定文件名")
            print("   示例: python view_articles.py view article_title.json")
            return

        filename = sys.argv[2]
        file_path = Path(default_dir) / filename

        # 如果不在默认目录，尝试当前目录
        if not file_path.exists():
            file_path = Path(filename)

        if not file_path.exists():
            print(f"❌ 文件不存在: {filename}")
            print(f"   搜索路径: {default_dir}")
            return

        view_article(file_path)

    else:
        print(f"❌ 未知命令: {command}")
        print("\n💡 使用方法:")
        print("  python view_articles.py <命令> [参数]")
        print("\n📋 命令:")
        print("  list [目录]     - 列出所有文章")
        print("  view <文件名>   - 查看文章详情")

if __name__ == "__main__":
    main()
