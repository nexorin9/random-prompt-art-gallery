/**
 * Random Prompt Art Gallery - Frontend JavaScript
 * 实现前端交互功能
 */

// 全局状态
let currentPrompt = null;
let currentImage = null;

// DOM 元素
const elements = {
    generateBtn: document.getElementById('generate-btn'),
    loading: document.getElementById('loading'),
    resultSection: document.getElementById('result-section'),
    generatedImage: document.getElementById('generated-image'),
    promptText: document.getElementById('prompt-text'),
    ratingSlider: document.getElementById('rating'),
    ratingValue: document.getElementById('rating-value'),
    commentInput: document.getElementById('comment'),
    submitBtn: document.getElementById('submit-btn')
};

// 初始化
document.addEventListener('DOMContentLoaded', function() {
    setupEventListeners();
    updateRatingDisplay(3);
});

// 设置事件监听
function setupEventListeners() {
    // 生成按钮
    if (elements.generateBtn) {
        elements.generateBtn.addEventListener('click', handleGenerate);
    }

    // 评分滑块
    if (elements.ratingSlider) {
        elements.ratingSlider.addEventListener('input', function(e) {
            updateRatingDisplay(e.target.value);
        });
    }

    // 提交按钮
    if (elements.submitBtn) {
        elements.submitBtn.addEventListener('click', handleSubmitEvaluation);
    }
}

// 更新评分显示
function updateRatingDisplay(rating) {
    const stars = '★'.repeat(Math.floor(rating)) + '☆'.repeat(5 - Math.floor(rating));
    if (elements.ratingValue) {
        elements.ratingValue.textContent = `${rating}/5`;
    }
}

// 处理生成按钮点击
async function handleGenerate() {
    // 显示加载状态
    if (elements.loading) elements.loading.classList.remove('hidden');
    if (elements.resultSection) elements.resultSection.classList.add('hidden');
    if (elements.generateBtn) elements.generateBtn.disabled = true;

    try {
        // 调用 API
        const response = await fetch('/api/v1/generate');
        const data = await response.json();

        if (response.ok) {
            // 显示结果
            currentPrompt = data.prompt;
            currentImage = data.image_url;

            if (elements.generatedImage) {
                elements.generatedImage.src = data.image_url;
            }

            if (elements.promptText) {
                elements.promptText.textContent = data.prompt;
            }

            if (elements.resultSection) {
                elements.resultSection.classList.remove('hidden');
            }

            // 重置表单
            if (elements.ratingSlider) {
                elements.ratingSlider.value = 3;
                updateRatingDisplay(3);
            }

            if (elements.commentInput) {
                elements.commentInput.value = '';
            }
        } else {
            alert(`生成失败: ${data.detail || '未知错误'}`);
        }
    } catch (error) {
        console.error('生成错误:', error);
        alert('生成失败，请检查网络连接');
    } finally {
        // 隐藏加载状态
        if (elements.loading) elements.loading.classList.add('hidden');
        if (elements.generateBtn) elements.generateBtn.disabled = false;
    }
}

// 处理提交评价
async function handleSubmitEvaluation() {
    if (!currentPrompt || !currentImage) {
        alert('请先生成一张图像');
        return;
    }

    const rating = parseInt(elements.ratingSlider.value);
    const comment = elements.commentInput.value;

    // 构建评价数据
    const evaluationData = {
        prompt: currentPrompt,
        image_url: currentImage,
        rating: rating,
        comment: comment
    };

    // 显示加载状态
    if (elements.loading) elements.loading.classList.remove('hidden');
    if (elements.submitBtn) elements.submitBtn.disabled = true;

    try {
        // 调用 API
        const response = await fetch('/api/v1/evaluate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(evaluationData)
        });

        const data = await response.json();

        if (response.ok) {
            alert('评分已提交！感谢您的参与！');
            elements.ratingSlider.value = 3;
            updateRatingDisplay(3);
            elements.commentInput.value = '';
            if (elements.loading) elements.loading.classList.add('hidden');
        } else {
            alert(`提交失败: ${data.detail || '未知错误'}`);
        }
    } catch (error) {
        console.error('提交错误:', error);
        alert('提交失败，请检查网络连接');
    } finally {
        // 隐藏加载状态
        if (elements.submitBtn) elements.submitBtn.disabled = false;
    }
}

// 添加加载状态提示
function setLoading(isLoading) {
    if (elements.loading) {
        if (isLoading) {
            elements.loading.classList.remove('hidden');
        } else {
            elements.loading.classList.add('hidden');
        }
    }
}

// 添加错误提示
function showError(message) {
    alert(message);
    console.error('Error:', message);
}
