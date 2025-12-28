import gradio as gr
from logic import optimize_prompt_with_qwen, generate_coloring_logic

with gr.Blocks(title="AI 服装线稿上色系统", theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🎨 AI 服装线稿上色系统")

    with gr.Row():
        with gr.Column(scale=1):
            input_img = gr.Image(label="1. 上传服装线稿", type="pil")
            user_input = gr.Textbox(label="2. 服装简单描述", placeholder="例如：晚礼服")
            btn_optimize = gr.Button("✨ 智能优化提示词 (Qwen)")

            prompt_options = gr.Radio(label="3. 选择生成的专业描述", choices=[])

            style_dropdown = gr.Dropdown(
                choices=["赛博朋克", "中式水墨", "多巴胺", "大地色系"],
                value="赛博朋克",
                label="4. 选择上色风格"
            )
            num_slider = gr.Slider(minimum=1, maximum=4, value=1, step=1, label="生成数量")
            btn_generate = gr.Button("🚀 开始智能上色", variant="primary")

        with gr.Column(scale=2):
            # 修正点：去掉 .style()，直接使用 columns
            output_gallery = gr.Gallery(label="上色效果预览", columns=2, height="auto")
            with gr.Row():
                time_info = gr.Number(label="生成耗时 (s)")
                cost_info = gr.Number(label="消耗算力点")

    # 事件绑定
    btn_optimize.click(
        fn=optimize_prompt_with_qwen,
        inputs=user_input,
        outputs=prompt_options
    )

    btn_generate.click(
        fn=generate_coloring_logic,
        inputs=[input_img, prompt_options, style_dropdown, num_slider],
        outputs=[output_gallery, time_info, cost_info]
    )

if __name__ == "__main__":
    demo.launch()