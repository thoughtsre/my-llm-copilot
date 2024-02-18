# my-llm-copilot

Was inspired to try and build a small LLM-enabled chatbot after seeing "Chat with RTX" by Nvidia (https://lnkd.in/gDyVZwWk) and being disappointed that it is only for Windows.

The application was based off the Nvidia demo on Github (https://lnkd.in/gj-AtiaP) with Llama-Index (https://lnkd.in/g7Zzrw8Y) as the backbone and Gradio (https://www.gradio.app/) as the frontend.

Key differences are:
✅ Used standard HuggingFace model pipelines instead of TensorRT (to be fair, Nvidia was trying to demonstrate the power of TensorRT)
✅ Used Mistral-7B-Instruct (loaded in 8bits) instead of Llama

In the screenshot below, I had Shakespeare's "Romeo and Juliet" in my vector store for RAG. The LLM was not only able answer factual questions, it was also able to infer relationships and alternate endings (see last questions).

What amazes me is how easy progress in AI/data science innovation has made something like this. Didn't take long for me to do this.

Importantly, I remember the early days of text generation when the responses from language models would always come back "weird".

Still to come...
💡 Ability to load documents from frontend
💡 Interact with services like Notion
💡 Packaging everything nicely into an installable package 