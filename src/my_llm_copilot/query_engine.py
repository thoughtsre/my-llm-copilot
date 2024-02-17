import os
from config import Config

from llama_index.core import {
    VectorStoreIndex,
    SimpleDirectoryReader,
    StorageContext,
    load_index_from_storage,
    LLMPredictor,
    Settings
}
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.huggingface import HuggingFaceLLM

Settings.embed_model = HuggingFaceEmbedding(
    model_name="BAAI/bge-small-en-v1.5"
)

Settings.llm = HuggingFaceLLM(
    model_name = "mistralai/Mistral-7B-v0.1",
    tokenizer_name = "mistralai/Mistral-7B-v0.1",
    device_map = "auto"
)

conf = Config.load()

class QueryEngine:
    
    def __init__(self):
        
        self.persist_dir = conf.data_dir / "storage"
            
        self.raw_data_dir = conf.data_dir / "raw"
        
        if not self.raw_data_dir.is_dir():
            
            os.makedirs(self.raw_data_dir, exist_ok=True)
            
        self.__init_doc_index()
        
        self.engine = self.index.as_query_engine()
        
        return
        
            
    def __init_doc_index(self):
        
        if not self.persist_dir.is_dir():
            
            documents = SimpleDirectoryReader(self.raw_data_dir).load_data()
            self.index = VectorStoreIndex.from_documents(documents)
            # store it for later
            index.storage_context.persist(persist_dir=self.persist_dir)
        else:
            # load the existing index
            storage_context = StorageContext.from_defaults(persist_dir=self.persist_dir)
            self.index = load_index_from_storage(storage_context)
            
        return
    
    def query(self, prompt: str):
        
        return self.engine.query(prompt)        
