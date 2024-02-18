from pathlib import Path
import logging
import gradio as gr

from config import Config
from query_engine import QueryEngine


logging.basicConfig(level=logging.INFO)

qengine = QueryEngine()

def chat(message, history):
    
    return qengine.query(message).response


if __name__ == "__main__":
    
    try:
        
        conf = Config.load()
    
    except:
        
        conf = Config.create("brobot", data_dir = Path("/media/binghao/data/brobot"))
    
    print(conf.__dict__)
    
    gr.ChatInterface(chat, title=conf.name).launch(inbrowser=True)