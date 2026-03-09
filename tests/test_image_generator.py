"""
测试图像生成器（使用 mock）
"""

import pytest
from unittest.mock import patch, MagicMock
import sys
import os

# 添加项目目录到 Python 路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))



class TestImageGenerator:
    """测试图像生成器"""

    @patch('generate_image.load_api_key')
    def test_generate_image_no_api_key(self, mock_load_api_key):
        """测试没有 API Key 时的错误处理"""
        mock_load_api_key.return_value = None

        import generate_image
        result = generate_image.generate_image("test prompt")

        assert result["status"] == "error"
        assert "未配置" in result["error"]
        assert result["image_url"] is None

    @patch('generate_image.load_api_key')
    @patch('generate_image.httpx.post')
    def test_generate_image_success(self, mock_post, mock_load_api_key):
        """测试成功生成图像"""
        mock_load_api_key.return_value = "test-key"

        # 模拟 API 响应
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "data": [{"url": "https://example.com/test-image.jpg"}]
        }
        mock_post.return_value = mock_response

        import generate_image
        result = generate_image.generate_image("test prompt")

        assert result["status"] == "success"
        assert result["image_url"] == "https://example.com/test-image.jpg"

    @patch('generate_image.load_api_key')
    @patch('generate_image.httpx.post')
    def test_generate_image_api_error(self, mock_post, mock_load_api_key):
        """测试 API 错误处理"""
        mock_load_api_key.return_value = "test-key"

        # 模拟错误响应
        mock_response = MagicMock()
        mock_response.status_code = 401
        mock_response.json.return_value = {"error": {"message": "Invalid API key"}}
        mock_post.return_value = mock_response

        import generate_image
        result = generate_image.generate_image("test prompt")

        assert result["status"] == "error"
        assert result["image_url"] is None

    def test_generate_image_with_cache(self):
        """测试带缓存的图像生成"""
        # 简单测试：函数存在且可调用
        import generate_image

        # 由于没有真实 API，这里只测试函数签名
        result = generate_image.generate_image_with_cache("test prompt")

        # 应该返回错误（因为没有 API Key），但函数应该正常执行
        assert "status" in result
        assert "image_url" in result


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
