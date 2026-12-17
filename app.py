import gradio as gr


def powitanie(imie: str, wykrzykniki: int) -> str:
    imie = imie.strip() or "świecie"
    return f"Cześć, {imie}" + "!" * int(wykrzykniki)


demo = gr.Interface(
    fn=powitanie,
    inputs=[
        gr.Textbox(label="Imię", placeholder="Wpisz imię..."),
        gr.Slider(1, 10, value=1, step=1, label="Liczba wykrzykników"),
    ],
    outputs=gr.Textbox(label="Wynik"),
    title="Prosta aplikacja demo",
    description="Push na GitHub -> automatyczny deploy na Hugging Face Spaces.",
)

if __name__ == "__main__":
    demo.launch()
