import os
import logging
from config import Config
from constants import *

from llama_index.core import (
    VectorStoreIndex,
    SimpleDirectoryReader,
    StorageContext,
    load_index_from_storage,
    Settings
)

from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.huggingface import HuggingFaceLLM


logger = logging.getLogger(__name__)

conf = Config.load()

class QueryEngine:
    
    def __init__(self):
        
        logger.debug("Ensuring data directories are present...")
        self.persist_dir = conf.data_dir / "storage"
            
        self.raw_data_dir = conf.data_dir / "raw"
        
        if not self.raw_data_dir.is_dir():
            
            os.makedirs(self.raw_data_dir, exist_ok=True)
        
        logger.info("Setting embedding model to ")
        Settings.embed_model = HuggingFaceEmbedding(
            model_name=DEFAULT_EMBEDDING_MODEL
        )

        Settings.llm = HuggingFaceLLM(
            model_name = DEFAULT_LLM,
            tokenizer_name = DEFAULT_LLM,
            device_map = "auto",
            model_kwargs={"load_in_8bit": True}
        )
            
        self.__init_doc_index()
        
        self.engine = self.index.as_query_engine()
        
        return
        
            
    def __init_doc_index(self):
        
        if not self.persist_dir.is_dir():
            
            documents = SimpleDirectoryReader(self.raw_data_dir).load_data()
            self.index = VectorStoreIndex.from_documents(documents)
            # store it for later
            self.index.storage_context.persist(persist_dir=self.persist_dir)
        else:
            # load the existing index
            storage_context = StorageContext.from_defaults(persist_dir=self.persist_dir)
            self.index = load_index_from_storage(storage_context)
            
        return
    
    def query(self, prompt: str):
        
        return self.engine.query(prompt)        
