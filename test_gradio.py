# 测试Gradio是否能正常运行

import gradio as gr

def greet(name):
    return f"Hello, {name}!"

# 创建一个简单的Gradio界面
with gr.Blocks() as app:
    name = gr.Textbox(label="Name")
    output = gr.Textbox(label="Output")
    greet_btn = gr.Button("Greet")
    greet_btn.click(greet, inputs=name, outputs=output)

# 运行应用
print("Starting Gradio app...")
app.launch(share=True)
