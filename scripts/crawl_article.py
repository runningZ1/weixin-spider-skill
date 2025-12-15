#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单爬取脚本
快速爬取单篇微信公众号文章
"""

import os
import sys
from datetime import datetime

# 添加scripts目录到Python路径
script_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, script_dir)

from weixin_spider_simple import WeixinSpiderWithImages

def crawl_single_article(url, download_images=True, headless=True, wait_time=10):
    """
    爬取单篇文章

    Args:
        url: 文章URL
        download_images: 是否下载图片
        headless: 是否无头模式
        wait_time: 等待时间
    """
    print("=" * 60)
    print("微信公众号文章爬取工具")
    print("=" * 60)
    print(f"📄 URL: {url}")
    print(f"🖼️  下载图片: {'是' if download_images else '否'}")
    print(f"🤖 无头模式: {'是' if headless else '否'}")
    print(f"⏱️  等待时间: {wait_time}秒")
    print("=" * 60)

    # 创建爬虫实例
    print("\n🚀 初始化爬虫...")
    spider = WeixinSpiderWithImages(
        headless=headless,
        wait_time=wait_time,
        download_images=download_images
    )

    try:
        # 爬取文章
        print("\n📡 开始爬取...")
        article_data = spider.crawl_article_by_url(url)

        if not article_data:
            print("❌ 爬取失败: 无法获取文章内容")
            return None

        # 保存文章
        print("\n💾 保存文章...")
        success = spider.save_article_to_file(article_data)

        if not success:
            print("❌ 保存失败")
            return None

        # 显示结果
        print("\n" + "=" * 60)
        print("✅ 爬取成功！")
        print("=" * 60)
        print(f"📝 标题: {article_data.get('title', 'N/A')}")
        print(f"👤 作者: {article_data.get('author', 'N/A')}")
        print(f"⏰ 时间: {article_data.get('publish_time', 'N/A')}")
        print(f"🔗 链接: {article_data.get('url', 'N/A')}")
        print(f"📊 字数: {len(article_data.get('content', '')):,} 字符")
        print(f"🖼️  图片: {len(article_data.get('images', []))} 张")
        print(f"📅 爬取: {article_data.get('crawl_time', 'N/A')}")
        print("=" * 60)

        return article_data

    except Exception as e:
        print(f"\n❌ 爬取失败: {str(e)}")
        return None

    finally:
        # 关闭爬虫
        spider.close()

def main():
    """主函数"""
    if len(sys.argv) < 2:
        print("\n📝 使用方法:")
        print("  python crawl_article.py <文章URL> [选项]")
        print("\n📋 参数:")
        print("  文章URL: 微信公众号文章完整链接")
        print("\n⚙️  可选参数:")
        print("  --no-images: 不下载图片")
        print("  --headless: 无头模式（默认）")
        print("  --no-headless: 显示浏览器窗口")
        print("  --wait <秒>: 页面等待时间（默认10秒）")
        print("\n💡 示例:")
        print("  python crawl_article.py https://mp.weixin.qq.com/s/xxxxx")
        print("  python crawl_article.py https://mp.weixin.qq.com/s/xxxxx --no-images")
        print("  python crawl_article.py https://mp.weixin.qq.com/s/xxxxx --no-headless --wait 15")
        return

    url = sys.argv[1]

    # 验证URL
    if not url.startswith('https://mp.weixin.qq.com/'):
        print("❌ 错误: 请输入有效的微信公众号文章URL")
        print("   格式: https://mp.weixin.qq.com/s/...")
        return

    # 解析可选参数
    download_images = '--no-images' not in sys.argv
    headless = '--no-headless' not in sys.argv
    wait_time = 10

    if '--wait' in sys.argv:
        try:
            wait_index = sys.argv.index('--wait')
            wait_time = int(sys.argv[wait_index + 1])
        except (IndexError, ValueError):
            print("❌ 错误: --wait 参数需要指定数值")
            return

    # 开始爬取
    crawl_single_article(url, download_images, headless, wait_time)

if __name__ == "__main__":
    main()
