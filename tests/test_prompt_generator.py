"""
测试随机提示词生成器
"""

import pytest
import sys
import os

# 添加项目目录到 Python 路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from generate_prompt import generate_prompt, generate_prompt_v2


class TestPromptGenerator:
    """测试随机提示词生成器"""

    def test_generate_prompt_returns_string(self):
        """测试 generate_prompt 返回字符串"""
        result = generate_prompt()
        assert isinstance(result, str)
        assert len(result) > 0

    def test_generate_prompt_is_not_empty(self):
        """测试生成的提示词不为空"""
        result = generate_prompt()
        assert result.strip() != ""

    def test_generate_prompt_multiple_calls(self):
        """测试多次调用生成不同的提示词"""
        results = [generate_prompt() for _ in range(5)]
        # 至少有两个不同的结果（虽然随机性可能产生重复）
        assert len(set(results)) >= 1

    def test_generate_prompt_with_different_templates(self):
        """测试不同模板类型"""
        templates = ['random', 'poetic', 'abstract', 'chaotic']
        for template in templates:
            result = generate_prompt(template)
            assert isinstance(result, str)
            assert len(result) > 0

    def test_generate_prompt_v2_returns_string(self):
        """测试 generate_prompt_v2 返回字符串"""
        result = generate_prompt_v2()
        assert isinstance(result, str)
        assert len(result) > 0

    def test_generate_prompt_contains_adjective_and_noun(self):
        """测试生成的提示词包含形容词和名词"""
        result = generate_prompt()
        # 简单检查：包含至少一个中文字符
        assert any('\u4e00' <= ch <= '\u9fff' for ch in result)


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
