#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文章内容分析工具
分析已爬取的文章内容，提取统计信息和关键词
"""

import os
import sys
import json
import re
from collections import Counter
from pathlib import Path

def load_article(file_path):
    """加载文章JSON文件"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"❌ 读取文件失败 {file_path}: {e}")
        return None

def extract_keywords(text, min_length=2, top_n=20):
    """提取关键词"""
    # 移除HTML标签
    text = re.sub(r'<[^>]+>', '', text)

    # 分词（简单的中文分词）
    words = re.findall(r'[\u4e00-\u9fa5a-zA-Z0-9]+', text)

    # 过滤长度和停用词
    stop_words = {'的', '了', '在', '是', '我', '你', '他', '她', '它', '我们', '你们', '他们', '一个', '这个', '那个', '可以', '没有', '如果', '因为', '所以', '但是', '然后', '这样', '那样', '现在', '时候', '自己', '非常', '已经', '还有', '这些', '那些', '什么', '怎么', '为什么', '哪里', '哪个', '怎么', '如何'}

    keywords = [word for word in words
                if len(word) >= min_length
                and word not in stop_words
                and not word.isdigit()]

    # 统计词频
    word_freq = Counter(keywords)

    return word_freq.most_common(top_n)

def analyze_article(article_data):
    """分析单篇文章"""
    if not article_data:
        return None

    content = article_data.get('content', '')
    title = article_data.get('title', '')
    author = article_data.get('author', '')

    # 基本统计
    char_count = len(content)
    word_count = len(content.split())
    paragraph_count = len(content.split('\n\n')) if content else 0

    # 提取关键词
    keywords = extract_keywords(content)

    # 图片统计
    images = article_data.get('images', [])
    image_count = len(images)
    downloaded_images = sum(1 for img in images if img.get('download_success', False))

    analysis = {
        'title': title,
        'author': author,
        'url': article_data.get('url', ''),
        'statistics': {
            'characters': char_count,
            'words': word_count,
            'paragraphs': paragraph_count,
            'images': image_count,
            'downloaded_images': downloaded_images
        },
        'top_keywords': [{'word': word, 'count': count} for word, count in keywords[:10]],
        'content_preview': content[:200] + '...' if len(content) > 200 else content
    }

    return analysis

def analyze_directory(directory):
    """分析目录下的所有文章"""
    articles_dir = Path(directory)
    if not articles_dir.exists():
        print(f"❌ 目录不存在: {directory}")
        return []

    json_files = list(articles_dir.glob('**/*.json'))
    if not json_files:
        print(f"❌ 目录下没有JSON文件: {directory}")
        return []

    print(f"📂 扫描目录: {directory}")
    print(f"📄 找到 {len(json_files)} 个文章文件\n")

    analyses = []
    for json_file in json_files:
        print(f"📖 分析: {json_file.name}")
        article = load_article(json_file)
        if article:
            analysis = analyze_article(article)
            if analysis:
                analyses.append(analysis)
                print(f"   ✅ {analysis['title'][:50]}...")
                print(f"      字数: {analysis['statistics']['characters']}, 关键词: {len(analysis['top_keywords'])}")

    return analyses

def generate_report(analyses, output_file='article_analysis_report.json'):
    """生成分析报告"""
    if not analyses:
        print("❌ 没有可分析的文章")
        return

    # 总体统计
    total_articles = len(analyses)
    total_chars = sum(a['statistics']['characters'] for a in analyses)
    total_images = sum(a['statistics']['images'] for a in analyses)
    total_downloaded = sum(a['statistics']['downloaded_images'] for a in analyses)

    # 词云数据（所有文章关键词合并）
    all_keywords = {}
    for analysis in analyses:
        for kw in analysis['top_keywords']:
            word = kw['word']
            count = kw['count']
            all_keywords[word] = all_keywords.get(word, 0) + count

    top_keywords_all = sorted(all_keywords.items(), key=lambda x: x[1], reverse=True)[:30]

    report = {
        'summary': {
            'total_articles': total_articles,
            'total_characters': total_chars,
            'total_images': total_images,
            'total_downloaded_images': total_downloaded,
            'average_characters_per_article': total_chars // total_articles if total_articles > 0 else 0,
            'image_download_rate': f"{total_downloaded / total_images * 100:.1f}%" if total_images > 0 else "0%"
        },
        'top_keywords_overall': [{'word': word, 'count': count} for word, count in top_keywords_all],
        'articles': analyses
    }

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print(f"\n📊 分析报告已生成: {output_file}")

    return report

def print_summary(report):
    """打印摘要信息"""
    summary = report['summary']

    print("\n" + "=" * 60)
    print("📊 文章分析报告摘要")
    print("=" * 60)
    print(f"文章总数: {summary['total_articles']} 篇")
    print(f"总字符数: {summary['total_characters']:,} 字符")
    print(f"平均字数: {summary['average_characters_per_article']:,} 字符/篇")
    print(f"总图片数: {summary['total_images']} 张")
    print(f"图片下载: {summary['total_downloaded_images']} 张 ({summary['image_download_rate']})")
    print("-" * 60)
    print("🔝 高频关键词 (Top 10):")
    for i, kw in enumerate(report['top_keywords_overall'][:10], 1):
        print(f"  {i:2d}. {kw['word']:15s} {kw['count']:3d}次")
    print("=" * 60)

def main():
    """主函数"""
    print("=" * 60)
    print("微信公众号文章内容分析工具")
    print("=" * 60)

    # 默认文章目录
    default_dir = os.path.join(os.path.dirname(__file__), '..', 'articles')

    if len(sys.argv) > 1:
        directory = sys.argv[1]
    else:
        directory = default_dir
        print(f"\n📂 未指定目录，使用默认: {directory}")

    if not os.path.exists(directory):
        print(f"❌ 目录不存在: {directory}")
        print("\n💡 使用方法:")
        print("  python analyze_articles.py [文章目录]")
        print("\n📝 示例:")
        print("  python analyze_articles.py")
        print("  python analyze_articles.py /path/to/articles")
        return

    # 分析文章
    analyses = analyze_directory(directory)

    if analyses:
        # 生成报告
        timestamp = max(a['url'].split('/')[-1][:10] if a['url'] else '' for a in analyses)
        output_file = f"article_analysis_{timestamp}.json" if timestamp else "article_analysis_report.json"
        report = generate_report(analyses, output_file)

        # 打印摘要
        if report:
            print_summary(report)
    else:
        print("\n❌ 没有找到可分析的文章")

if __name__ == "__main__":
    main()
