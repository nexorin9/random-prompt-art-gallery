"""
随机提示词生成器
生成毫无意义的随机短语用于 AI 艺术创作
"""

import random

# 形容词列表 - 颜色相关
COLOR_adjectives = [
    "紫色的", "蓝色的", "红色的", "绿色的", "黄色的", "橙色的", "粉色的",
    "黑色的", "白色的", "灰色的", "彩虹色的", "金属色的", "透明的",
    "闪烁的", "发光的", "暗淡的", "霓虹色的"
]

# 形容词列表 - 形状相关
SHAPE_adjectives = [
    "方形的", "圆形的", "三角形的", "螺旋形的", "不规则的",
    " fractal 的", "模糊的", "锐利的", "柔软的", "硬质的",
    "无限延伸的", "扭曲的", "破碎的", "液态的", "气态的"
]

# 形容词列表 - 情感/抽象相关
EMOTION_adjectives = [
    "哭泣的", "微笑的", "愤怒的", "困惑的", "沉思的",
    "狂喜的", "忧郁的", "疯狂的", "平静的", "混乱的",
    "孤独的", "迷失的", "永恒的", "瞬间的", "沉重的"
]

# 名词列表 - 抽象概念
ABSTRACT_nouns = [
    "时间", "空间", "意识", "梦境", "记忆",
    "寂静", "喧嚣", "孤独", "自由", "永恒",
    "虚无", "存在", "可能性", "未来", "过去"
]

# 名词列表 - 物体
OBJECT_nouns = [
    "方块", "圆点", "线条", "波纹", "粒子",
    "镜子", "窗户", "门", "路径", "深渊",
    "岛屿", "河流", "山脉", "云朵", "星辰"
]

# 名词列表 - 声音
SOUND_nouns = [
    "声音", "噪音", "音乐", "低语", "尖叫",
    "回声", "振动", "嗡鸣", "爆裂声", "滴答声"
]

# 动词列表 - 动作
ACTION_verbs = [
    "跳跃", "旋转", "消散", "凝聚", "膨胀",
    "收缩", "闪烁", "闪烁", "漂浮", "坠落",
    "分裂", "合并", "蒸发", "冻结", "燃烧"
]

# 动词列表 - 状态
STATE_verbs = [
    "存在", "消失", "永恒", "变化", "静止",
    "生长", "衰老", "重生", " decay", "spirit"
]


def generate_prompt(template_type: str = "random") -> str:
    """
    生成随机提示词

    Args:
        template_type: 模板类型，可选 'random', 'poetic', 'abstract'

    Returns:
        随机生成的提示词短语
    """
    templates = {
        "random": [
            lambda: random.choice(COLOR_adjectives) + random.choice(OBJECT_nouns),
            lambda: random.choice(SHAPE_adjectives) + random.choice(ABSTRACT_nouns),
            lambda: random.choice(COLOR_adjectives) + random.choice(EMOTION_adjectives) + random.choice(OBJECT_nouns),
            lambda: random.choice(EMOTION_adjectives) + random.choice(SOUND_nouns),
        ],
        "poetic": [
            lambda: random.choice(COLOR_adjectives) + random.choice(ABSTRACT_nouns),
            lambda: random.choice(EMOTION_adjectives) + "的" + random.choice(OBJECT_nouns),
            lambda: random.choice(SHAPE_adjectives) + "的" + random.choice(ABSTRACT_nouns),
            lambda: random.choice(COLOR_adjectives) + "的" + random.choice(SOUND_nouns),
        ],
        "abstract": [
            lambda: random.choice(ABSTRACT_nouns) + "的" + random.choice(EMOTION_adjectives),
            lambda: random.choice(OBJECT_nouns) + "的" + random.choice(SHAPE_adjectives),
            lambda: random.choice(EMOTION_adjectives) + random.choice(ABSTRACT_nouns),
            lambda: random.choice(COLOR_adjectives) + random.choice(ABSTRACT_nouns),
        ],
    }

    # default to random if invalid type
    selected_templates = templates.get(template_type, templates["random"])

    return random.choice(selected_templates)()


def generate_prompt_v2(template_type: str = "random") -> str:
    """
    生成随机提示词 v2，提供更多样化的输出

    Args:
        template_type: 模板类型，可选 'random', 'poetic', 'abstract', 'chaotic'

    Returns:
        随机生成的提示词短语
    """
    # Extended templates
    extended_templates = {
        "random": [
            # 形容词 + 名词
            lambda: random.choice(COLOR_adjectives + SHAPE_adjectives + EMOTION_adjectives) +
                   random.choice(OBJECT_nouns + SOUND_nouns + ABSTRACT_nouns),
            # 形容词 + 动词 + 名词
            lambda: random.choice(COLOR_adjectives) +
                   random.choice(ACTION_verbs) +
                   random.choice(OBJECT_nouns),
            # 颜色 + 抽象概念
            lambda: random.choice(COLOR_adjectives) + random.choice(ABSTRACT_nouns),
            # 情感 + 抽象概念
            lambda: random.choice(EMOTION_adjectives) + random.choice(ABSTRACT_nouns),
        ],
        "poetic": [
            lambda: "一个" + random.choice(COLOR_adjectives) + "的" + random.choice(ABSTRACT_nouns),
            lambda: random.choice(EMOTION_adjectives) + "的" + random.choice(OBJECT_nouns) + "的" + random.choice(SOUND_nouns),
            lambda: random.choice(COLOR_adjectives) + "的" + random.choice(ABSTRACT_nouns) + "在" + random.choice(STATE_verbs),
        ],
        "abstract": [
            lambda: random.choice(ABSTRACT_nouns) + "的" + random.choice(EMOTION_adjectives) + "形态",
            lambda: random.choice(OBJECT_nouns) + "的" + random.choice(SHAPE_adjectives) + "变化",
            lambda: random.choice(COLOR_adjectives) + "的" + random.choice(ABSTRACT_nouns) + "流动",
        ],
        "chaotic": [
            lambda: random.choice(COLOR_adjectives) + random.choice(SHAPE_adjectives) + random.choice(EMOTION_adjectives) + random.choice(OBJECT_nouns),
            lambda: random.choice(ACTION_verbs) + random.choice(ABSTRACT_nouns) + "的" + random.choice(EMOTION_adjectives) + random.choice(OBJECT_nouns),
        ],
    }

    selected_templates = extended_templates.get(template_type, extended_templates["random"])

    return random.choice(selected_templates)()


if __name__ == "__main__":
    # Test the generator
    print("Testing random prompt generator:")
    print("=" * 50)

    for i in range(5):
        print(f"Random: {generate_prompt('random')}")

    print("-" * 50)
    for i in range(5):
        print(f"Poetic: {generate_prompt('poetic')}")

    print("-" * 50)
    for i in range(5):
        print(f"Abstract: {generate_prompt('abstract')}")
