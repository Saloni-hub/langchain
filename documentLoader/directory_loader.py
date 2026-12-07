from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader = DirectoryLoader(
    path='books',
    glob='*.pdf',
    loader_cls=PyPDFLoader
)

# docs = loader.load() # taking much time to load because we load both pdf in one time so use lazy_loading instat of load

lazy_docs = loader.lazy_load()

# print(len(docs))

# print(docs[10].page_content)
# print(docs[10].metadata)

for document in lazy_docs:
    print(document.metadata)
