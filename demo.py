"""
演示脚本 - Random Prompt Art Gallery
自动运行完整流程并输出结果
"""

import sys
import os
from pathlib import Path

# 添加项目目录到 Python 路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

import generate_prompt
import generate_image
import evaluate


def demo_generate_prompt():
    """演示提示词生成"""
    print("=" * 60)
    print("演示 1: 随机提示词生成")
    print("=" * 60)

    templates = ['random', 'poetic', 'abstract', 'chaotic']
    for template in templates:
        print(f"\n模板: {template}")
        for i in range(3):
            prompt = generate_prompt.generate_prompt(template)
            print(f"  - {prompt}")


def demo_evaluate_system():
    """演示评价系统"""
    print("\n" + "=" * 60)
    print("演示 2: 评价系统")
    print("=" * 60)

    # 清空评价文件以便演示
    eval_path = project_root / "data" / "evaluations.csv"
    if eval_path.exists():
        eval_path.unlink()

    # 保存示例评价
    sample_evaluations = [
        {
            "prompt": "紫色的哭泣声",
            "image_url": "https://example.com/image1.jpg",
            "rating": 5,
            "comment": "非常震撼的作品！"
        },
        {
            "prompt": "方形的时间",
            "image_url": "https://example.com/image2.jpg",
            "rating": 4,
            "comment": "独特的视角"
        },
        {
            "prompt": "流动的寂静",
            "image_url": "https://example.com/image3.jpg",
            "rating": 3,
            "comment": "有点抽象"
        }
    ]

    for data in sample_evaluations:
        result = evaluate.save_evaluation(data)
        print(f"保存评价: {result}")

    # 加载并显示评价
    evaluations = evaluate.load_evaluations()
    print(f"\n已保存 {len(evaluations)} 条评价")

    # 显示统计信息
    stats = evaluate.get_stats()
    print(f"\n统计信息:")
    print(f"  - 总评价数: {stats['total']}")
    print(f"  - 平均评分: {stats['average_rating']}")
    print(f"  - 评分分布: {stats['rating_distribution']}")


def demo_prompt_persistence():
    """演示提示词持久化"""
    print("\n" + "=" * 60)
    print("演示 3: 提示词持久化")
    print("=" * 60)

    prompts = evaluate.load_prompts()
    print(f"已保存的提示词数量: {len(prompts)}")


def demo_image_generator():
    """演示图像生成器（带 API Key 检查）"""
    print("\n" + "=" * 60)
    print("演示 4: 图像生成器")
    print("=" * 60)

    # 检查 API Key
    api_key = generate_image.load_api_key()
    if not api_key:
        print("\n注意: DALL_E_API_KEY 未配置")
        print("请在 .env 文件中设置你的 API Key 以启用图像生成功能")
        print("\n示例提示词:")
        for i in range(3):
            prompt = generate_prompt.generate_prompt()
            print(f"  - '{prompt}'")
    else:
        print("API Key 已配置！可以调用 DALL-E API 生成图像")
        # 实际调用会在有 API Key 时执行


def main():
    """运行所有演示"""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 10 + "Random Prompt Art Gallery Demo" + " " * 14 + "║")
    print("╚" + "=" * 58 + "╝")
    print("\n这是一个演示脚本，展示项目的核心功能")

    # 运行所有演示
    demo_generate_prompt()
    demo_evaluate_system()
    demo_prompt_persistence()
    demo_image_generator()

    # 总结
    print("\n" + "=" * 60)
    print("演示完成！")
    print("=" * 60)
    print("\n下一步:")
    print("1. 复制 .env.example 到 .env")
    print("2. 添加你的 DALL-E API Key 到 .env")
    print("3. 运行 'uvicorn main:app --reload' 启动服务")
    print("4. 访问 http://localhost:8000 开始使用")

    return 0


if __name__ == "__main__":
    sys.exit(main())
