"""
================================================================================
DOCUMENT LOADERS - Complete Guide
================================================================================

From the Agentic AI Roadmap - Phase 2: RAG Core (Data Injection Layer)

Document Loaders - "Chat with PDF, Chat with folder, Web page ingestion"
"""

print("=" * 70)
print("DOCUMENT LOADERS - Complete Guide")
print("=" * 70)

import json
from dataclasses import dataclass
from typing import List, Dict, Any, Optional, Generator
from pathlib import Path


# =============================================================================
# SECTION 1: DOCUMENT LOADER TYPES
# =============================================================================

LOADER_TYPES = """
================================================================================
SECTION 1: DOCUMENT LOADER TYPES
================================================================================

FROM ROADMAP - PHASE 2 LOADERS:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. PDF Loaders
2. Directory Loader
3. CSV / JSON Loader
4. Web Loader
5. S3 Loader

LOADER STRUCTURE:
━━━━━━━━━━━━━━━━━
Document = {
    "page_content": str,     # The actual text
    "metadata": {
        "source": str,       # File path or URL
        "page": int,         # Page number (for PDFs)
        "title": str,        # Document title
        ...
    }
}
"""
print(LOADER_TYPES)


@dataclass
class Document:
    """A loaded document."""
    page_content: str
    metadata: Dict[str, Any]
    
    def __repr__(self):
        return f"Document(content_length={len(self.page_content)}, source={self.metadata.get('source', 'unknown')})"


# =============================================================================
# SECTION 2: PDF LOADER
# =============================================================================

PDF_LOADER = """
================================================================================
SECTION 2: PDF LOADER
================================================================================

LIBRARIES:
━━━━━━━━━━
1. PyPDF2 / pypdf - Basic text extraction
2. pdfplumber - Better formatting, tables
3. PyMuPDF (fitz) - Fast, feature-rich
4. LangChain loaders - Integrated with ecosystem

CHALLENGES:
━━━━━━━━━━━
- Scanned PDFs (need OCR)
- Tables and complex layouts
- Multi-column text
- Headers/footers removal
"""
print(PDF_LOADER)

print(">>> PDF Loader Example")
print("-" * 40)


class PDFLoader:
    """Load documents from PDF files."""
    
    def __init__(self, file_path: str):
        self.file_path = file_path
    
    def load(self) -> List[Document]:
        """Load PDF and return documents (one per page)."""
        # In production with pypdf:
        # from pypdf import PdfReader
        # reader = PdfReader(self.file_path)
        # documents = []
        # for i, page in enumerate(reader.pages):
        #     text = page.extract_text()
        #     documents.append(Document(
        #         page_content=text,
        #         metadata={"source": self.file_path, "page": i}
        #     ))
        # return documents
        
        # Mock implementation
        return [
            Document(
                page_content=f"[Mock PDF content from page {i}]",
                metadata={"source": self.file_path, "page": i}
            )
            for i in range(3)
        ]
    
    def load_with_ocr(self) -> List[Document]:
        """Load scanned PDF with OCR."""
        # Would use pytesseract or similar
        # pdf2image to convert pages to images
        # tesseract to extract text
        pass


# Demo
loader = PDFLoader("/path/to/document.pdf")
docs = loader.load()
print(f"Loaded {len(docs)} pages from PDF")
for doc in docs:
    print(f"  {doc}")


# =============================================================================
# SECTION 3: DIRECTORY LOADER
# =============================================================================

DIRECTORY_LOADER = """
================================================================================
SECTION 3: DIRECTORY LOADER
================================================================================

"Chat with folder of documents"

FEATURES:
━━━━━━━━━
- Recursive directory traversal
- Multiple file type support
- Glob pattern matching
- Progress tracking
"""
print(DIRECTORY_LOADER)

print(">>> Directory Loader Example")
print("-" * 40)


class DirectoryLoader:
    """Load all documents from a directory."""
    
    LOADER_MAP = {
        ".pdf": "PDFLoader",
        ".txt": "TextLoader",
        ".csv": "CSVLoader",
        ".json": "JSONLoader",
        ".md": "MarkdownLoader"
    }
    
    def __init__(self, directory: str, glob_pattern: str = "**/*",
                 recursive: bool = True):
        self.directory = Path(directory)
        self.glob_pattern = glob_pattern
        self.recursive = recursive
    
    def _get_loader(self, file_path: Path):
        """Get appropriate loader for file type."""
        suffix = file_path.suffix.lower()
        return self.LOADER_MAP.get(suffix, "TextLoader")
    
    def load(self) -> List[Document]:
        """Load all documents from directory."""
        documents = []
        
        # Mock: In production would iterate files
        mock_files = [
            ("doc1.pdf", "PDF content here"),
            ("data.json", '{"key": "value"}'),
            ("notes.txt", "Plain text notes")
        ]
        
        for filename, content in mock_files:
            loader_type = self._get_loader(Path(filename))
            documents.append(Document(
                page_content=content,
                metadata={
                    "source": str(self.directory / filename),
                    "loader": loader_type
                }
            ))
            print(f"  Loaded: {filename} using {loader_type}")
        
        return documents


# Demo
dir_loader = DirectoryLoader("/path/to/documents/")
docs = dir_loader.load()
print(f"\nTotal documents loaded: {len(docs)}")


# =============================================================================
# SECTION 4: CSV/JSON LOADER
# =============================================================================

CSV_JSON_LOADER = """
================================================================================
SECTION 4: CSV / JSON LOADER
================================================================================

CSV CONSIDERATIONS:
━━━━━━━━━━━━━━━━━━━
- One document per row vs entire file
- Column selection
- Header handling
- Large file streaming

JSON CONSIDERATIONS:
━━━━━━━━━━━━━━━━━━━━
- Nested structures
- Array of objects vs single object
- JSON Lines (NDJSON) for streaming
"""
print(CSV_JSON_LOADER)

print(">>> CSV/JSON Loader Example")
print("-" * 40)


class CSVLoader:
    """Load documents from CSV files."""
    
    def __init__(self, file_path: str, content_column: str = None,
                 metadata_columns: List[str] = None):
        self.file_path = file_path
        self.content_column = content_column
        self.metadata_columns = metadata_columns or []
    
    def load(self) -> List[Document]:
        """Load CSV as documents."""
        # In production with pandas:
        # import pandas as pd
        # df = pd.read_csv(self.file_path)
        # documents = []
        # for _, row in df.iterrows():
        #     content = row[self.content_column] if self.content_column else str(row.to_dict())
        #     metadata = {col: row[col] for col in self.metadata_columns}
        #     documents.append(Document(page_content=content, metadata=metadata))
        
        # Mock
        return [
            Document(
                page_content="Row 1: Product A, $10, Electronics",
                metadata={"source": self.file_path, "row": 1}
            ),
            Document(
                page_content="Row 2: Product B, $20, Clothing",
                metadata={"source": self.file_path, "row": 2}
            )
        ]


class JSONLoader:
    """Load documents from JSON files."""
    
    def __init__(self, file_path: str, jq_schema: str = None,
                 content_key: str = None):
        self.file_path = file_path
        self.jq_schema = jq_schema
        self.content_key = content_key
    
    def load(self) -> List[Document]:
        """Load JSON as documents."""
        # In production:
        # with open(self.file_path) as f:
        #     data = json.load(f)
        # 
        # if isinstance(data, list):
        #     return [Document(...) for item in data]
        # else:
        #     return [Document(page_content=json.dumps(data), ...)]
        
        # Mock
        return [
            Document(
                page_content='{"id": 1, "text": "First item"}',
                metadata={"source": self.file_path, "index": 0}
            )
        ]


# Demo
csv_loader = CSVLoader("/path/to/data.csv", content_column="description")
csv_docs = csv_loader.load()
print(f"Loaded {len(csv_docs)} rows from CSV")


# =============================================================================
# SECTION 5: WEB LOADER
# =============================================================================

WEB_LOADER = """
================================================================================
SECTION 5: WEB LOADER
================================================================================

APPROACHES:
━━━━━━━━━━━
1. requests + BeautifulSoup - Static pages
2. Playwright / Selenium - Dynamic pages (JavaScript)
3. Scrapy - Large-scale crawling

CLEANING:
━━━━━━━━━
- Remove scripts/styles
- Extract main content
- Handle navigation/headers
- Convert to plain text
"""
print(WEB_LOADER)

print(">>> Web Loader Example")
print("-" * 40)


class WebLoader:
    """Load documents from web pages."""
    
    def __init__(self, url: str, use_playwright: bool = False):
        self.url = url
        self.use_playwright = use_playwright
    
    def _fetch_static(self) -> str:
        """Fetch static page content."""
        # In production:
        # import requests
        # from bs4 import BeautifulSoup
        # 
        # response = requests.get(self.url)
        # soup = BeautifulSoup(response.content, 'html.parser')
        # 
        # # Remove scripts and styles
        # for script in soup(["script", "style", "nav", "footer"]):
        #     script.decompose()
        # 
        # return soup.get_text(separator='\n', strip=True)
        
        return f"[Mock web content from {self.url}]"
    
    def _fetch_dynamic(self) -> str:
        """Fetch dynamic page with JavaScript rendering."""
        # In production with Playwright:
        # from playwright.sync_api import sync_playwright
        # 
        # with sync_playwright() as p:
        #     browser = p.chromium.launch()
        #     page = browser.new_page()
        #     page.goto(self.url)
        #     content = page.content()
        #     browser.close()
        # 
        # # Then parse with BeautifulSoup
        
        return f"[Mock dynamic web content from {self.url}]"
    
    def load(self) -> List[Document]:
        """Load web page as document."""
        if self.use_playwright:
            content = self._fetch_dynamic()
        else:
            content = self._fetch_static()
        
        return [Document(
            page_content=content,
            metadata={
                "source": self.url,
                "type": "web",
                "dynamic": self.use_playwright
            }
        )]


# Demo
web_loader = WebLoader("https://example.com/article")
web_docs = web_loader.load()
print(f"Loaded web page: {web_docs[0].metadata['source']}")


# =============================================================================
# SECTION 6: S3 LOADER
# =============================================================================

S3_LOADER = """
================================================================================
SECTION 6: S3 LOADER
================================================================================

CONSIDERATIONS:
━━━━━━━━━━━━━━━
- Authentication (AWS credentials)
- Streaming for large files
- Prefix filtering
- Pagination for many objects
"""
print(S3_LOADER)

print(">>> S3 Loader Example")
print("-" * 40)


class S3Loader:
    """Load documents from S3 bucket."""
    
    def __init__(self, bucket: str, prefix: str = "",
                 aws_region: str = "us-east-1"):
        self.bucket = bucket
        self.prefix = prefix
        self.region = aws_region
    
    def load(self) -> List[Document]:
        """Load documents from S3."""
        # In production with boto3:
        # import boto3
        # 
        # s3 = boto3.client('s3', region_name=self.region)
        # paginator = s3.get_paginator('list_objects_v2')
        # 
        # documents = []
        # for page in paginator.paginate(Bucket=self.bucket, Prefix=self.prefix):
        #     for obj in page.get('Contents', []):
        #         key = obj['Key']
        #         response = s3.get_object(Bucket=self.bucket, Key=key)
        #         content = response['Body'].read().decode('utf-8')
        #         documents.append(Document(
        #             page_content=content,
        #             metadata={"source": f"s3://{self.bucket}/{key}"}
        #         ))
        
        # Mock
        return [
            Document(
                page_content="[S3 document content]",
                metadata={"source": f"s3://{self.bucket}/{self.prefix}doc.txt"}
            )
        ]


# Demo
s3_loader = S3Loader("my-bucket", prefix="documents/")
s3_docs = s3_loader.load()
print(f"Loaded from S3: {s3_docs[0].metadata['source']}")


# =============================================================================
# SECTION 7: BUILD EXAMPLES
# =============================================================================

BUILD_EXAMPLES = """
================================================================================
SECTION 7: BUILD EXAMPLES FROM ROADMAP
================================================================================

1. Chat with PDF
2. Chat with folder of documents
3. Web page ingestion
"""
print(BUILD_EXAMPLES)

print(">>> Chat with PDF Pipeline")
print("-" * 40)


def chat_with_pdf_pipeline(pdf_path: str, query: str):
    """Complete pipeline: Load → Chunk → Embed → Search → Generate."""
    
    # 1. Load
    print("1. Loading PDF...")
    loader = PDFLoader(pdf_path)
    docs = loader.load()
    print(f"   Loaded {len(docs)} pages")
    
    # 2. Chunk (simplified)
    print("2. Chunking documents...")
    chunks = []
    for doc in docs:
        # Simple chunking by splitting
        text = doc.page_content
        chunk_size = 500
        for i in range(0, len(text), chunk_size):
            chunks.append(Document(
                page_content=text[i:i+chunk_size],
                metadata={**doc.metadata, "chunk": i // chunk_size}
            ))
    print(f"   Created {len(chunks)} chunks")
    
    # 3. Embed (mock)
    print("3. Generating embeddings...")
    # embeddings = embed_documents([c.page_content for c in chunks])
    
    # 4. Store in vector DB (mock)
    print("4. Storing in vector DB...")
    # vector_store.add(chunks, embeddings)
    
    # 5. Search (mock)
    print(f"5. Searching for: '{query}'")
    relevant_chunks = chunks[:3]  # Mock top 3
    
    # 6. Generate response (mock)
    print("6. Generating response...")
    context = "\n".join([c.page_content for c in relevant_chunks])
    prompt = f"Context: {context}\n\nQuestion: {query}\n\nAnswer:"
    
    return f"[Response to '{query}' based on PDF content]"


result = chat_with_pdf_pipeline("/path/to/doc.pdf", "What is the main topic?")
print(f"\nResult: {result}")


# =============================================================================
# INTERVIEW QUESTIONS
# =============================================================================

INTERVIEW_QA = """
================================================================================
DOCUMENT LOADERS INTERVIEW QUESTIONS
================================================================================

Q1: What are the main document loaders for RAG?
A: PDF, CSV/JSON, Web (static/dynamic), Directory (batch), S3/cloud storage.
   Each has specific libraries and considerations.

Q2: How do you handle scanned PDFs?
A: Use OCR (Tesseract, AWS Textract, Google Vision).
   1. Convert PDF pages to images
   2. Run OCR on images
   3. Post-process extracted text

Q3: How do you load JavaScript-rendered web pages?
A: Use headless browser (Playwright, Selenium).
   1. Launch browser
   2. Navigate to URL
   3. Wait for content to load
   4. Extract rendered HTML
   5. Clean and parse

Q4: What's the difference between requests and Playwright for web loading?
A: requests: Static HTML only, fast, simple
   Playwright: Renders JavaScript, slower, handles SPAs
   Use requests first, Playwright only when needed.

Q5: How do you handle large CSV files?
A: 1. Stream with chunks (pandas chunksize parameter)
   2. Process rows iteratively
   3. Use Dask for parallel processing
   4. Consider columnar formats (Parquet)

Q6: How do you clean web content?
A: 1. Remove <script>, <style>, <nav>, <footer>
   2. Extract main content area
   3. Convert to plain text
   4. Remove extra whitespace
   5. Handle special characters

Q7: What metadata should you preserve when loading?
A: Source (file path, URL), page number, timestamp, author,
   file type, section headers, any structured data.
   Enables filtering and source attribution.

Q8: How do you handle multiple file types in a directory?
A: Map file extensions to loaders. Use factory pattern.
   .pdf → PDFLoader, .csv → CSVLoader, etc.
   Fallback to TextLoader for unknown types.

Q9: How do you optimize S3 loading for large buckets?
A: 1. Use pagination (list_objects_v2)
   2. Filter by prefix
   3. Parallel downloads
   4. Stream large files
   5. Cache frequently accessed

Q10: How do you handle encoding issues?
A: 1. Detect encoding (chardet library)
   2. Use utf-8-sig for BOM
   3. Fallback encodings (latin-1)
   4. Log and skip problematic files
"""
print(INTERVIEW_QA)


# =============================================================================
# SUMMARY
# =============================================================================

print("\n" + "=" * 70)
print("✅ DOCUMENT LOADERS COMPLETE!")
print("=" * 70)
print("""
COVERED FROM ROADMAP PHASE 2:
✓ PDF Loaders (PyPDF, OCR)
✓ Directory Loader
✓ CSV / JSON Loader
✓ Web Loader (requests + BeautifulSoup)
✓ Playwright (for dynamic pages)
✓ Cleaning HTML
✓ Removing scripts/styles
✓ S3 Loader

BUILD EXAMPLES:
✓ Chat with PDF
✓ Chat with folder of documents
✓ Web page ingestion
""")
