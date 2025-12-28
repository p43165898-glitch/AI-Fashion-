import dashscope
from dashscope import Generation, ImageSynthesis
import gradio as gr


dashscope.api_key = "阿里云api"


def optimize_prompt_with_qwen(user_input):
    """调用通义千问扩写提示词"""
    if not user_input:
        return gr.update(choices=[], value=None)

    prompt = f"你是一位资深服装设计师。请根据关键词'{user_input}'，构思4个不同视角的服装视觉描述。要求：包含材质、光影，每条一行。"
    try:
        response = Generation.call(
            model=Generation.Models.qwen_max,
            prompt=prompt,
            result_format='message'
        )
        if response.status_code == 200:
            content = response.output.choices[0].message.content
            lines = [l.strip().lstrip('1234.- ') for l in content.split('\n') if len(l.strip()) > 5]
            return gr.update(choices=lines[:4], value=lines[0] if lines else None)
        return gr.update(choices=["API调用失败"], value=None)
    except Exception as e:
        return gr.update(choices=[f"错误: {str(e)}"], value=None)


def generate_coloring_logic(image, prompt, style, num_images):
    """调用通义万相生成图片"""
    if not prompt:
        prompt = "时尚服装设计"

    # 强化风格差异的映射表
    style_map = {
        "赛博朋克": "Cyberpunk style, neon lighting, futuristic fabric, blue and purple tones",
        "中式水墨": "Traditional Chinese ink painting style, watercolor wash, artistic elegance",
        "多巴胺": "Vibrant colors, high saturation, playful and bright fashion, candy colors",
        "大地色系": "Earth tones, Morandi colors, minimalist cashmere texture, warm lighting"
    }

    style_desc = style_map.get(style, "High-quality fashion photography")
    final_prompt = f"{style_desc}, {prompt}, full body shot, plain background, 8k resolution"

    print(f"正在请求指令: {final_prompt}")  # 终端调试信息

    try:
        rsp = ImageSynthesis.call(
            model=ImageSynthesis.Models.wanx_v1,
            prompt=final_prompt,
            n=int(num_images),
            size='1024*1024'
        )
        if rsp.status_code == 200:
            img_urls = [res['url'] for res in rsp.output.results]
            return img_urls, 6.5, int(num_images) * 15
        return [], 0, 0
    except Exception as e:
        print(f"生成异常: {e}")
        return [], 0, 0