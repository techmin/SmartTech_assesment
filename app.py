import gradio as gr
from agent import agent

def chat_response(message, history):
    # Gradio history is in [[user, bot], ...] format or [message, response] pairs
    # agent.get_response handles internal memory via LangChain
    response = agent.get_response(message)
    return response

# Build Gradio UI
theme = gr.themes.Soft(
    primary_hue="blue",
    secondary_hue="gray",
    neutral_hue="slate",
).set(
    button_primary_background_fill="*primary_600",
    button_primary_background_fill_hover="*primary_700",
)

# Custom CSS to make the input box stand out
custom_css = """
.gradio-container { max-width: 800px; margin: auto; }
#chat-input textarea {
    border: 2px solid #2563eb !important;
    border-radius: 8px !important;
    padding: 12px !important;
    font-size: 16px !important;
    background-color: #f8fafc !important;
    box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1) !important;
}
#chat-input textarea:focus {
    border-color: #1d4ed8 !important;
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.2) !important;
}
"""

with gr.Blocks(theme=theme, css=custom_css) as demo:
    gr.Markdown("# 🤖 Thoughtful AI Customer Support")
    gr.Markdown("Welcome! I'm here to help you with your questions about Thoughtful AI's healthcare automation agents.")
    
    chat_interface = gr.ChatInterface(
        fn=chat_response,
        chatbot=gr.Chatbot(height=500, label="Thoughtful AI Support Agent"),
        textbox=gr.Textbox(
            placeholder="Ask me anything about EVA, CAM, or PHIL...", 
            container=True, 
            scale=7,
            elem_id="chat-input"
        ),
        examples=["What does EVA do?", "How does PHIL work?", "What are the benefits of Thoughtful AI?"],
        cache_examples=False,
    )

if __name__ == "__main__":
    demo.launch()
