---
name: zqwen-image
description: Z-Image 首图生成 + Qwen 迭代编辑的对话式图片工作流。用户用自然语言提出“生成一张/把上一张改成…”时使用；自动决定走 Z 生成（model_index=4）或 Qwen 编辑（model_index=19/18），并支持记住上一次 image_url 作为编辑源。适用于 OpenClaw 对话中需要图像生成与多轮迭代修改的场景。
---

# Z + Qwen Image Workflow

## Overview
对话式图片工作流：**Z 负责首图生成**，**Qwen 负责迭代编辑**。用户只说自然语言，系统自动选择生成或编辑，并可使用上一次生成的图做编辑源。

## Decision Rules (对话判断)
- **没有上一张图** → 走 Z 生成（model_index=4）
- **出现明显迭代意图**（改/调整/换/增加/删除/更…）→ 走 Qwen 编辑
- **用户提供图片 URL** → 强制走 Qwen 编辑，并使用该 URL 作为 image_source

## Quick Start (Scripts)
使用 `scripts/zqwen_image.py` 执行 API 调用；API Key 通过环境变量 `EXACG_API_KEY` 提供。

## 尺寸策略（写给模型）
- **用户明确指定尺寸**：直接使用用户尺寸（如 512×512、768×768、1024×1024）。
- **用户未提尺寸（生成模式）**：按提示词自动推断尺寸：
  1) **比例关键词**优先（如 `1:1`、`16:9`、`3:4`、`4:5` 等）→ 使用对应尺寸。
  2) 命中**横版关键词**（横版/横向/横构图/宽幅/横图/横屏/landscape/wide/widescreen）→ **1536×1024**。
  3) 命中**竖版关键词**（竖版/竖向/纵向/竖构图/竖图/竖屏/portrait）→ **1024×1536**。
  4) **都未命中** → 默认 **1024×1536**。
- **编辑模式**：如未指定尺寸，沿用输入图尺寸。
- **最大边限制**：宽高上限 **2048**（超出会被截断到 2048）。

> 目的：把尺寸决策显式化，避免模型“未指定尺寸时不命中默认”的含糊行为。

### 1) Z 生成（首图）
```bash
python3 /home/node/.openclaw/workspace/skills/zqwen-image/scripts/zqwen_image.py generate \
  --prompt "赛博朋克城市夜景，霓虹雨，细节丰富" \
  --negative-prompt "模糊，低质，变形" \
  --width 512 --height 512 \
  --steps 8 --cfg 7.0 \
  --model-index 4
```

### 2) Qwen 编辑（使用上一张图）
```bash
python3 scripts/zqwen_image.py edit \
  --prompt "把背景改成黄昏，并增加薄雾" \
  --use-last \
  --model-index 19
```

### 3) Qwen 编辑（指定图 URL）
```bash
python3 scripts/zqwen_image.py edit \
  --prompt "增加彩色灯光，色调更冷" \
  --image-source "https://example.com/input.jpg" \
  --model-index 19
```

## Conversational Examples (User-facing)
- “用Z生成：赛博朋克城市夜景，霓虹雨，细节丰富”
- “生成一张二次元少女头像，柔光，浅色背景”
- “把上一张背景改成黄昏”
- “增加一点雾气，色调更冷”
- “用Qwen修改这张：https://xxx.jpg，把背景更丰富”

## State Handling
脚本会把**上一次生成的 image_url** 记录在 `~/.openclaw/workspace/.openclaw/zqwen_last.json`，用于迭代编辑。

## References
- API 参数细节：`references/api.md`
