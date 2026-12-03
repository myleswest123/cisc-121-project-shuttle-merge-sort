import gradio as gr
import os

# TODO: merge sort with step tracking goes here

# TODO: Gradio interface goes here
with gr.Blocks() as demo:
    gr.Markdown("# Shuttle Stop Crowd Ranking (Merge Sort)")

demo.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860))
)
