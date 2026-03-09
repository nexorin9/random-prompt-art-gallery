# 配置说明

## 获取 DALL-E API Key

1. 访问 [OpenAI Platform](https://platform.openai.com/)
2. 登录或注册账号
3. 进入 [API Keys](https://platform.openai.com/api-keys) 页面
4. 创建一个新的 API Key

## 配置 API Key

1. 复制 `.env.example` 文件到 `.env`：
   ```bash
   cp .env.example .env
   ```

2. 编辑 `.env` 文件，填入你的 API Key：
   ```
   DALL_E_API_KEY=sk-your_actual_api_key_here
   ```

3. 保存文件

## 安全提示

- **不要**将 `.env` 文件提交到版本控制系统（git）
- 使用 `.env.example` 作为模板分享给团队
- 如需重置 API Key，在 OpenAI 平台删除并重新生成

## 验证配置

启动应用后，如果配置正确，图像生成功能将正常工作：
```bash
uvicorn main:app --reload
```

如果 API Key 错误或缺失，应用会显示相应的错误信息。
