"""
FastAPI 主应用
Random Prompt Art Gallery 的后端 API 服务器
"""

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import generate_prompt
import generate_image
import evaluate
import os
import csv
import json
from io import StringIO
from pathlib import Path

app = FastAPI(
    title="Random Prompt Art Gallery API",
    description="API for generating random prompts and creating AI art",
    version="1.0.0"
)

# CORS 中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 静态文件
app.mount("/static", StaticFiles(directory="static"), name="static")

# Jinja2 模板
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def read_index(request: Request):
    """首页"""
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/gallery", response_class=HTMLResponse)
async def read_gallery(request: Request):
    """画廊页面"""
    evaluations = evaluate.load_evaluations()
    return templates.TemplateResponse("gallery.html", {
        "request": request,
        "evaluations": evaluations
    })


@app.get("/stats", response_class=HTMLResponse)
async def read_stats(request: Request):
    """统计页面"""
    stats = evaluate.get_stats()
    evaluations = evaluate.load_evaluations()
    return templates.TemplateResponse("stats.html", {
        "request": request,
        "stats": stats,
        "evaluations": evaluations
    })


# API v1 路由

@app.get("/api/v1/generate")
async def api_generate():
    """
    生成随机提示词并返回图像

    Returns:
        {
            "prompt": str,
            "image_url": str,
            "size": str
        }
    """
    # 生成随机提示词
    prompt = generate_prompt.generate_prompt()

    # 使用该提示词生成图像
    result = generate_image.generate_image(prompt)

    if result.get("status") == "success":
        return {
            "prompt": prompt,
            "image_url": result["image_url"],
            "size": result.get("size", "256x256")
        }
    else:
        raise HTTPException(
            status_code=500,
            detail=result.get("error", "Image generation failed")
        )


@app.post("/api/v1/evaluate")
async def api_evaluate(data: dict):
    """
    保存用户评分

    Args:
        data: {
            "prompt": str,
            "image_url": str,
            "rating": int (1-5),
            "comment": str (optional)
        }

    Returns:
        {
            "status": "success",
            "evaluation_id": int
        }
    """
    required_fields = ["prompt", "image_url", "rating"]
    for field in required_fields:
        if field not in data:
            raise HTTPException(
                status_code=400,
                detail=f"Missing required field: {field}"
            )

    # 验证评分范围
    rating = data.get("rating", 0)
    if not isinstance(rating, int) or rating < 1 or rating > 5:
        raise HTTPException(
            status_code=400,
            detail="Rating must be an integer between 1 and 5"
        )

    # 保存评价
    result = evaluate.save_evaluation(data)

    if result.get("status") == "success":
        return result
    else:
        raise HTTPException(
            status_code=500,
            detail="Failed to save evaluation"
        )


@app.get("/api/v1/stats")
async def api_stats():
    """
    获取评价统计信息

    Returns:
        {
            "total": int,
            "average_rating": float,
            "rating_distribution": dict,
            "max_rating": int,
            "min_rating": int
        }
    """
    stats = evaluate.get_stats()
    return stats


@app.get("/health")
async def health_check():
    """健康检查端点"""
    return {"status": "healthy", "service": "Random Prompt Art Gallery API"}


# 导出功能路由

@app.get("/api/v1/export/evaluations")
async def api_export_evaluations():
    """
    导出所有评价到 CSV

    Returns:
        CSV 文件下载
    """
    evaluations = evaluate.load_evaluations()

    if not evaluations:
        raise HTTPException(
            status_code=404,
            detail="No evaluations found"
        )

    # 创建 CSV 字符串
    output = StringIO()
    fieldnames = ['id', 'prompt', 'image_url', 'rating', 'comment', 'timestamp']
    writer = csv.DictWriter(output, fieldnames=fieldnames)
    writer.writeheader()
    for eval_data in evaluations:
        writer.writerow(eval_data)

    output.seek(0)
    csv_content = output.getvalue()

    return JSONResponse(
        content={"csv_data": csv_content},
        headers={
            "Content-Disposition": "attachment; filename=evaluations.csv",
            "Content-Type": "text/csv"
        }
    )


@app.get("/api/v1/export/prompts")
async def api_export_prompts():
    """
    导出所有生成的提示词到 JSON

    Returns:
        JSON 文件下载
    """
    prompts = evaluate.load_prompts()

    if not prompts:
        raise HTTPException(
            status_code=404,
            detail="No prompts found"
        )

    return JSONResponse(
        content={"prompts": prompts},
        headers={
            "Content-Disposition": "attachment; filename=prompts.json",
            "Content-Type": "application/json"
        }
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
