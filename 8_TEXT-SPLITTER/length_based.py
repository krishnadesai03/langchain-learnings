from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

# text = """Maggi is a globally recognized food brand, originally invented in Switzerland in the 1880s by Julius Maggi and later acquired by Nestlé. Famous for its umami-rich liquid seasonings, the brand is especially celebrated worldwide for its iconic "2-minute" instant noodles, which are a beloved, quick-to-cook comfort food customized with local vegetables, cheeses, and spices."""

splitter = CharacterTextSplitter(
    chunk_size = 100,
    chunk_overlap = 0,
    separator = ''
)

# result = splitter.split_text(text)

loader = PyPDFLoader('7_DOCUMENT-LOADER\Krishna - FADS_Internship Reflection Report.pdf')
docs = loader.load()

result = splitter.split_documents(docs)
print(result[0])
print(result[0].page_content)