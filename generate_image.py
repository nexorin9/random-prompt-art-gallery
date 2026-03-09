"""
DALL-E 图像生成器
调用 OpenAI DALL-E API 生成图像
"""

import os
import httpx
import json
from pathlib import Path
from typing import Optional, Dict, Any
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()


def load_api_key() -> Optional[str]:
    """
    从 .env 文件读取 DALL-E API Key

    Returns:
        API Key 字符串，如果未配置则返回 None
    """
    api_key = os.getenv("DALL_E_API_KEY")

    if not api_key or api_key == "your_api_key_here":
        return None

    return api_key


def get_cache_path() -> Path:
    """
    获取图像缓存目录

    Returns:
        缓存目录的 Path 对象
    """
    cache_dir = Path(__file__).parent / "data" / "images"
    cache_dir.mkdir(parents=True, exist_ok=True)
    return cache_dir


def save_prompt_history(prompt: str, image_url: str):
    """
    保存提示词到历史记录

    Args:
        prompt: 提示词
        image_url: 生成的图像 URL
    """
    import evaluate

    evaluate.save_prompt({
        "prompt": prompt,
        "image_url": image_url,
        "timestamp": None
    })


def generate_image(prompt: str, size: str = "256x256") -> Dict[str, Any]:
    """
    使用 DALL-E API 生成图像

    Args:
        prompt: 提示词（中文或英文）
        size: 图像尺寸，可选 '256x256', '512x512', '1024x1024'

    Returns:
        包含 image_url 和 status 的字典
    """
    api_key = load_api_key()

    if not api_key:
        return {
            "status": "error",
            "error": "DALL_E_API_KEY 未配置，请在 .env 文件中设置 API Key",
            "image_url": None
        }

    # 支持的尺寸
    valid_sizes = ["256x256", "512x512", "1024x1024"]
    if size not in valid_sizes:
        size = "256x256"

    # API 端点
    api_url = "https://api.openai.com/v1/images/generations"

    # 请求头
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    # 请求体
    data = {
        "model": "dall-e-2",
        "prompt": prompt,
        "n": 1,
        "size": size
    }

    try:
        # 发送请求
        response = httpx.post(api_url, headers=headers, json=data, timeout=30.0)

        # 检查响应状态
        if response.status_code == 200:
            result = response.json()
            image_url = result.get("data", [{}])[0].get("url")

            if image_url:
                # 保存提示词到历史记录
                save_prompt_history(prompt, image_url)

                return {
                    "status": "success",
                    "image_url": image_url,
                    "prompt": prompt,
                    "size": size
                }
            else:
                return {
                    "status": "error",
                    "error": "API 返回不包含图像 URL",
                    "image_url": None,
                    "raw_response": result
                }
        elif response.status_code == 401:
            return {
                "status": "error",
                "error": "API Key 无效或未授权",
                "image_url": None,
                "status_code": response.status_code
            }
        elif response.status_code == 429:
            return {
                "status": "error",
                "error": "API 调用频率超限",
                "image_url": None,
                "status_code": response.status_code
            }
        else:
            error_detail = response.json().get("error", {}).get("message", "未知错误")
            return {
                "status": "error",
                "error": f"API 调用失败: {error_detail}",
                "image_url": None,
                "status_code": response.status_code
            }

    except httpx.TimeoutException:
        return {
            "status": "error",
            "error": "API 请求超时",
            "image_url": None
        }
    except httpx.RequestError as e:
        return {
            "status": "error",
            "error": f"网络请求错误: {str(e)}",
            "image_url": None
        }
    except Exception as e:
        return {
            "status": "error",
            "error": f"未知错误: {str(e)}",
            "image_url": None
        }


def generate_image_with_cache(prompt: str, size: str = "256x256") -> Dict[str, Any]:
    """
    带缓存机制的图像生成函数

    Args:
        prompt: 提示词
        size: 图像尺寸

    Returns:
        包含 image_url 和 cache_info 的字典
    """
    import hashlib

    # 生成提示词的哈希作为缓存 key
    prompt_hash = hashlib.md5(prompt.encode('utf-8')).hexdigest()
    cache_path = get_cache_path() / f"{prompt_hash}.json"

    # 检查缓存
    if cache_path.exists():
        try:
            with open(cache_path, 'r', encoding='utf-8') as f:
                cached_data = json.load(f)
            return {
                "status": "success",
                "image_url": cached_data.get("image_url"),
                "prompt": prompt,
                "size": cached_data.get("size", size),
                "cached": True,
                "cache_path": str(cache_path)
            }
        except Exception:
            pass

    # 生成图像
    result = generate_image(prompt, size)

    # 如果成功，缓存结果
    if result.get("status") == "success":
        cache_data = {
            "prompt": prompt,
            "image_url": result.get("image_url"),
            "size": size,
            "timestamp": str(Path(cache_path).stat().st_mtime if Path(cache_path).exists() else None)
        }
        with open(cache_path, 'w', encoding='utf-8') as f:
            json.dump(cache_data, f, ensure_ascii=False, indent=2)

        result["cached"] = False
        result["cache_path"] = str(cache_path)

        # 保存提示词到历史记录
        save_prompt_history(prompt, image_url)

    return result


if __name__ == "__main__":
    # Test the image generator
    print("Testing DALL-E image generator:")
    print("=" * 50)

    # Test with a simple prompt
    test_prompt = "a colorfulabstract painting with vibrant colors"
    print(f"Prompt: {test_prompt}")
    print()

    result = generate_image(test_prompt)
    print(json.dumps(result, indent=2, ensure_ascii=False))
