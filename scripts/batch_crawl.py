#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信公众号文章批量爬取工具
支持从URL列表批量爬取文章并保存
"""

import os
import sys
import json
import time
from datetime import datetime
from pathlib import Path

# 添加scripts目录到Python路径
script_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, script_dir)

from weixin_spider_simple import WeixinSpiderWithImages

def load_urls_from_file(filename):
    """从文件加载URL列表"""
    urls = []
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    urls.append(line)
        print(f"✅ 从 {filename} 加载了 {len(urls)} 个URL")
        return urls
    except FileNotFoundError:
        print(f"❌ 文件未找到: {filename}")
        return []
    except Exception as e:
        print(f"❌ 读取文件失败: {e}")
        return []

def batch_crawl(urls, download_images=True, headless=True, wait_time=10, delay=2):
    """
    批量爬取文章

    Args:
        urls: URL列表
        download_images: 是否下载图片
        headless: 是否无头模式
        wait_time: 等待时间
        delay: 每次爬取间隔（秒）
    """
    if not urls:
        print("❌ URL列表为空")
        return

    # 创建爬虫实例
    spider = WeixinSpiderWithImages(
        headless=headless,
        wait_time=wait_time,
        download_images=download_images
    )

    results = []
    success_count = 0
    failed_count = 0

    print(f"\n🚀 开始批量爬取 {len(urls)} 篇文章...")
    print(f"   - 图片下载: {'开启' if download_images else '关闭'}")
    print(f"   - 无头模式: {'开启' if headless else '关闭'}")
    print(f"   - 爬取间隔: {delay}秒")
    print("-" * 60)

    for i, url in enumerate(urls, 1):
        print(f"\n[{i}/{len(urls)}] 正在爬取: {url}")

        try:
            start_time = time.time()
            article_data = spider.crawl_article_by_url(url)

            if article_data:
                # 保存文章
                spider.save_article_to_file(article_data)

                elapsed_time = time.time() - start_time
                print(f"   ✅ 成功: {article_data.get('title', '')[:50]}...")
                print(f"   ⏱️  用时: {elapsed_time:.1f}秒")
                print(f"   📄 字数: {len(article_data.get('content', ''))}")
                print(f"   🖼️  图片: {len(article_data.get('images', []))}")

                results.append({
                    'url': url,
                    'status': 'success',
                    'title': article_data.get('title'),
                    'time': elapsed_time,
                    'word_count': len(article_data.get('content', '')),
                    'image_count': len(article_data.get('images', []))
                })
                success_count += 1
            else:
                print(f"   ❌ 失败: 无法获取文章内容")
                results.append({
                    'url': url,
                    'status': 'failed',
                    'error': '无法获取文章内容'
                })
                failed_count += 1

        except Exception as e:
            print(f"   ❌ 失败: {str(e)}")
            results.append({
                'url': url,
                'status': 'failed',
                'error': str(e)
            })
            failed_count += 1

        # 爬取间隔
        if i < len(urls):
            print(f"   ⏳ 等待 {delay} 秒...")
            time.sleep(delay)

    # 关闭爬虫
    spider.close()

    # 生成报告
    generate_report(results, success_count, failed_count)

def generate_report(results, success_count, failed_count):
    """生成批量爬取报告"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    report_file = f"batch_crawl_report_{timestamp}.json"

    report = {
        'timestamp': timestamp,
        'summary': {
            'total': len(results),
            'success': success_count,
            'failed': failed_count,
            'success_rate': f"{success_count / len(results) * 100:.1f}%" if results else "0%"
        },
        'results': results
    }

    with open(report_file, 'w', encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print("\n" + "=" * 60)
    print("📊 批量爬取完成")
    print("=" * 60)
    print(f"总计: {len(results)} 篇")
    print(f"成功: {success_count} 篇 ({success_count / len(results) * 100:.1f}%)" if results else "成功: 0 篇")
    print(f"失败: {failed_count} 篇 ({failed_count / len(results) * 100:.1f}%)" if results else "失败: 0 篇")
    print(f"报告已保存: {report_file}")
    print("=" * 60)

def main():
    """主函数"""
    print("=" * 60)
    print("微信公众号文章批量爬取工具")
    print("=" * 60)

    # 检查命令行参数
    if len(sys.argv) < 2:
        print("\n📝 使用方法:")
        print("  python batch_crawl.py <url_list_file> [options]")
        print("\n📋 参数:")
        print("  url_list_file: 包含URL列表的文件（每行一个URL）")
        print("\n⚙️  可选参数:")
        print("  --no-images: 不下载图片")
        print("  --headless: 无头模式（默认）")
        print("  --no-headless: 显示浏览器")
        print("  --delay <秒>: 爬取间隔（默认2秒）")
        print("\n💡 示例:")
        print("  python batch_crawl.py urls.txt")
        print("  python batch_crawl.py urls.txt --no-images --delay 5")
        print("\n📄 创建一个包含URL的文件:")
        print("  # urls.txt")
        print("  https://mp.weixin.qq.com/s/article1")
        print("  https://mp.weixin.qq.com/s/article2")
        print("  https://mp.weixin.qq.com/s/article3")
        return

    url_file = sys.argv[1]

    # 解析可选参数
    download_images = '--no-images' not in sys.argv
    headless = '--no-headless' not in sys.argv
    delay = 2

    if '--delay' in sys.argv:
        try:
            delay_index = sys.argv.index('--delay')
            delay = int(sys.argv[delay_index + 1])
        except (IndexError, ValueError):
            print("❌ 错误: --delay 参数需要指定数值")
            return

    # 加载URL列表
    urls = load_urls_from_file(url_file)
    if not urls:
        return

    # 开始批量爬取
    batch_crawl(urls, download_images, headless, delay=delay)

if __name__ == "__main__":
    main()
