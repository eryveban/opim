# ExACG Image API Reference (sd.exacg.cc)

## Endpoint
- POST https://sd.exacg.cc/api/v1/generate_image

## Auth
- Header: Authorization: Bearer YOUR_API_KEY
- Header: Content-Type: application/json

## Core Parameters
- prompt (string, required): text prompt
- negative_prompt (string, optional): avoid content
- width (int, optional, default 512)
- height (int, optional, default 512)
- steps (int, optional, default 20) — **Z-Image recommend 8**
- cfg (float, optional, default 7.0)
- model_index (int, optional, default 0)
- seed (int, optional, default -1)

## Edit-only Parameter
- image_source (string, required for Qwen Edit): public URL of source image

## Model Notes (confirmed by user)
- model_index=4: Z-Image (text-to-image). Steps=8 recommended.
- model_index=19: Qwen Image Edit (image editing). Requires image_source + prompt.
- model_index=18: Qwen Image Edit (alternate edit model).
- model_index=9: deprecated (author not updated).

## Response (success)
{
  "success": true,
  "message": "图像生成成功",
  "data": {
    "image_url": "https://example.com/image.jpg",
    "image_id": "12345",
    "model_name": "模型名称",
    "points_used": 1,
    "remaining_points": 99
  }
}

## Response (error)
{
  "error": "错误描述信息"
}
