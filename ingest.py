from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

import re
import settings
import DefiningClasses
import AiTools 



#Page markers from the dblspc Guidelines document
HEADER= "Industry group Quick win Area What to measure"

STARTS = [r"Playbook:", r"What good looks like:", r"Exploring\.", r"Experimenting\.", r"Scaling\.", r"Watch for:", r"Industry notes:", r"Quick-win library", r"\u25cf", r"Keep it to one" ]

#reads pdf
def break_lines(text):
    """
    Start a new line wherever a heading or paragraph begins.
    """
    return re.sub("("+ "|".join(STARTS)+")",r"\n\1",text)

def read_lines(path):
    """
    Read a file as a list of clean, non-empty lines, with one item per line. 
    """
    pages = PyPDFLoader(path).load()
    text= " ".join("".join(page.page_content.split("\n")) for page in pages)
    text =" ".join(text.split())

    text = text.replace(HEADER, "\nWhat to measure\nNext step with dblspc\n",1)

    lines =break_lines(text).split("\n")
    lines = [line.strip("\u25cf ") for line in lines]
    return [line for line in lines if line]

#Load document

def load_documents():
   
    lines = read_lines(settings.MATERIALS)
    return [Document(page_content="\n".join(lines))]
           
def chunk_documents(documents):
    splitter = RecursiveCharacterTextSplitter(chunk_size= 500, chunk_overlap=100)
    chunks = splitter.split_documents(documents)
    for number, chunk in enumerate(chunks):
        chunk.metadata["id"] = f"c{number:02}"
    return chunks

#embedd

COLLECTION = "materials"
COSINE = {"hnsw": {"space":"cosine"}}

def build_store():
    Chroma(collection_name=COLLECTION, 
           persist_directory=settings.CHROMA_DIR).delete_collection() 
    chunks = chunk_documents(load_documents())
    return Chroma.from_documents(
        documents=chunks,
        embedding = GoogleGenerativeAIEmbeddings(model=settings.EMBED_MODEL),
        ids=[chunk.metadata["id"] for chunk in chunks],
        collection_name = COLLECTION,
        persist_directory=settings.CHROMA_DIR,
        collection_configuration=COSINE)
def open_store():
    return Chroma(
           collection_name=COLLECTION,
           embedding_function=GoogleGenerativeAIEmbeddings(model=settings.EMBED_MODEL),
           persist_directory=settings.CHROMA_DIR,
           collection_configuration=COSINE)

if __name__=="__main__":
    store = build_store()
    print(len(store.get()["ids"]), "chunks stored")
