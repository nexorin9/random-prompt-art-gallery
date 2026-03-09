"""
用户评分数据存储系统
实现对用户评价的持久化存储
"""

import csv
import json
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any, Optional


def get_data_dir() -> Path:
    """
    获取数据存储目录

    Returns:
        数据目录的 Path 对象
    """
    data_dir = Path(__file__).parent / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    return data_dir


def get_evaluations_path() -> Path:
    """
    获取评价数据文件路径

    Returns:
        evaluations.csv 的完整路径
    """
    return get_data_dir() / "evaluations.csv"


def get_prompts_path() -> Path:
    """
    获取提示词历史文件路径

    Returns:
        prompts.json 的完整路径
    """
    return get_data_dir() / "prompts.json"


def initialize_evaluations_file():
    """
    初始化 evaluations.csv 文件，添加表头
    """
    path = get_evaluations_path()
    if not path.exists():
        with open(path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['id', 'prompt', 'image_url', 'rating', 'comment', 'timestamp'])


def save_evaluation(data: dict) -> Dict[str, Any]:
    """
    保存用户评价到 CSV 文件

    Args:
        data: 包含 prompt, image_url, rating, comment 的字典

    Returns:
        包含保存结果的字典
    """
    path = get_evaluations_path()

    # 初始化文件（如果不存在）
    initialize_evaluations_file()

    # 生成唯一 ID
    evaluations = load_evaluations()
    if evaluations:
        max_id = max(e['id'] for e in evaluations)
        new_id = max_id + 1
    else:
        new_id = 1

    # 准备数据
    evaluation = {
        'id': new_id,
        'prompt': data.get('prompt', ''),
        'image_url': data.get('image_url', ''),
        'rating': data.get('rating', 0),
        'comment': data.get('comment', ''),
        'timestamp': datetime.now().isoformat()
    }

    # 写入 CSV
    with open(path, 'a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['id', 'prompt', 'image_url', 'rating', 'comment', 'timestamp'])
        writer.writerow(evaluation)

    return {
        'status': 'success',
        'evaluation_id': new_id,
        'timestamp': evaluation['timestamp']
    }


def load_evaluations() -> List[Dict[str, Any]]:
    """
    从 CSV 文件加载所有评价数据

    Returns:
        评价数据列表
    """
    path = get_evaluations_path()

    if not path.exists():
        return []

    evaluations = []
    with open(path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # 转换 rating 和 id 为整数
            row['rating'] = int(row['rating']) if row['rating'] else 0
            row['id'] = int(row['id']) if row['id'] else 0
            evaluations.append(row)

    return evaluations


def get_stats() -> Dict[str, Any]:
    """
    获取评价统计信息

    Returns:
        包含统计信息的字典
    """
    evaluations = load_evaluations()

    if not evaluations:
        return {
            'total': 0,
            'average_rating': 0,
            'rating_distribution': {1: 0, 2: 0, 3: 0, 4: 0, 5: 0},
            'most_rated': None,
            'least_rated': None
        }

    total = len(evaluations)
    ratings = [e['rating'] for e in evaluations]
    average_rating = sum(ratings) / total

    # 评分分布
    rating_distribution = {i: 0 for i in range(1, 6)}
    for r in ratings:
        rating_distribution[r] += 1

    # 找到最高分和最低分的评价
    max_rating = max(ratings)
    min_rating = min(ratings)

    most_rated = [e for e in evaluations if e['rating'] == max_rating][:3]
    least_rated = [e for e in evaluations if e['rating'] == min_rating][:3]

    return {
        'total': total,
        'average_rating': round(average_rating, 2),
        'rating_distribution': rating_distribution,
        'max_rating': max_rating,
        'min_rating': min_rating,
        'most_rated_count': len(most_rated),
        'least_rated_count': len(least_rated)
    }


# 提示词相关功能
def save_prompt(prompt_data: dict) -> Dict[str, Any]:
    """
    保存生成的提示词到 JSON 文件

    Args:
        prompt_data: 包含 prompt, image_url, timestamp 的字典

    Returns:
        保存结果
    """
    path = get_prompts_path()

    # 加载现有数据
    if path.exists():
        with open(path, 'r', encoding='utf-8') as f:
            prompts = json.load(f)
    else:
        prompts = []

    # 添加新提示词
    prompt_entry = {
        'id': len(prompts) + 1,
        'prompt': prompt_data.get('prompt', ''),
        'image_url': prompt_data.get('image_url', ''),
        'timestamp': prompt_data.get('timestamp', datetime.now().isoformat()),
        'template_type': prompt_data.get('template_type', 'random')
    }
    prompts.append(prompt_entry)

    # 保存回文件
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(prompts, f, ensure_ascii=False, indent=2)

    return {
        'status': 'success',
        'prompt_id': prompt_entry['id']
    }


def load_prompts() -> List[Dict[str, Any]]:
    """
    加载所有生成的提示词

    Returns:
        提示词列表
    """
    path = get_prompts_path()

    if not path.exists():
        return []

    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def filter_prompts(
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    min_rating: Optional[int] = None,
    max_rating: Optional[int] = None
) -> List[Dict[str, Any]]:
    """
    根据条件筛选提示词

    Args:
        start_date: 开始日期（ISO 格式）
        end_date: 结束日期（ISO 格式）
        min_rating: 最小评分
        max_rating: 最大评分

    Returns:
        筛选后的提示词列表
    """
    prompts = load_prompts()
    evaluations = load_evaluations()

    # 构建 提示词->评价 映射
    eval_map = {e['prompt']: e for e in evaluations}

    filtered = []
    for prompt in prompts:
        eval_data = eval_map.get(prompt['prompt'], {})

        # 日期筛选
        if start_date and prompt['timestamp'] < start_date:
            continue
        if end_date and prompt['timestamp'] > end_date:
            continue

        # 评分筛选
        if min_rating is not None:
            rating = eval_data.get('rating', 0)
            if rating < min_rating:
                continue
        if max_rating is not None:
            rating = eval_data.get('rating', 0)
            if rating > max_rating:
                continue

        # 合并数据
        filtered_prompt = {**prompt, 'rating': eval_data.get('rating', 0)}
        filtered.append(filtered_prompt)

    return filtered


if __name__ == "__main__":
    # 测试 evaluation 系统
    print("Testing evaluation data storage:")
    print("=" * 50)

    # 测试保存评价
    test_evaluation = {
        'prompt': '测试提示词',
        'image_url': 'https://example.com/test.jpg',
        'rating': 4,
        'comment': '这是一次测试评价'
    }

    result = save_evaluation(test_evaluation)
    print(f"Save evaluation result: {result}")

    # 测试加载评价
    evaluations = load_evaluations()
    print(f"Loaded {len(evaluations)} evaluations")

    # 测试统计
    stats = get_stats()
    print(f"Statistics: {stats}")
