import os
import sys
from pathlib import Path
from typing import List
from docling.document_converter import DocumentConverter

def process_document(file_path: str, output_dir: str = "output", use_ocr: bool = False) -> None:
    """
    Process a single document using docling.

    Args:
        file_path: Path to the document to process
        output_dir: Directory to save output files
        use_ocr: Whether to use OCR for text extraction
    """
    try:
        print(f"Processing: {file_path}")
        if use_ocr:
            print("  OCR enabled for text extraction")
            # Set environment variable for OCR
            os.environ["DOCLING_USE_OCR"] = "true"
        else:
            os.environ["DOCLING_USE_OCR"] = "false"

        # Create converter
        converter = DocumentConverter()

        result = converter.convert(file_path)

        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        base_name = Path(file_path).stem

        markdown_path = output_path / f"{base_name}.md"
        with open(markdown_path, "w", encoding="utf-8") as f:
            f.write(result.document.export_to_markdown())
        print(f"  → Markdown saved to: {markdown_path}")

        json_path = output_path / f"{base_name}.json"
        with open(json_path, "w", encoding="utf-8") as f:
            # Try to export as JSON using the model_dump_json method
            f.write(result.document.model_dump_json(indent=2))
        print(f"  → JSON saved to: {json_path}")

        print(f"  ✓ Successfully processed: {file_path}\n")

    except Exception as e:
        print(f"  ✗ Error processing {file_path}: {str(e)}\n", file=sys.stderr)

def process_url(url: str, output_dir: str = "output", use_ocr: bool = False) -> None:
    """
    Process a document from URL using docling.

    Args:
        url: URL of the document to process
        output_dir: Directory to save output files
        use_ocr: Whether to use OCR for text extraction
    """
    try:
        print(f"Processing URL: {url}")
        if use_ocr:
            print("  OCR enabled for text extraction")
            # Set environment variable for OCR
            os.environ["DOCLING_USE_OCR"] = "true"
        else:
            os.environ["DOCLING_USE_OCR"] = "false"

        # Create converter
        converter = DocumentConverter()
        result = converter.convert(url)

        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        from urllib.parse import urlparse
        base_name = Path(urlparse(url).path).stem or "document"

        markdown_path = output_path / f"{base_name}.md"
        with open(markdown_path, "w", encoding="utf-8") as f:
            f.write(result.document.export_to_markdown())
        print(f"  → Markdown saved to: {markdown_path}")

        json_path = output_path / f"{base_name}.json"
        with open(json_path, "w", encoding="utf-8") as f:
            # Try to export as JSON using the model_dump_json method
            f.write(result.document.model_dump_json(indent=2))
        print(f"  → JSON saved to: {json_path}")

        print(f"  ✓ Successfully processed: {url}\n")

    except Exception as e:
        print(f"  ✗ Error processing {url}: {str(e)}\n", file=sys.stderr)

def find_documents(directory: str = "documents") -> List[str]:
    """
    Find all supported documents in a directory.

    Args:
        directory: Directory to search for documents

    Returns:
        List of document file paths
    """
    supported_extensions = ['.pdf', '.docx', '.pptx', '.xlsx', '.html', '.txt', '.md']
    documents = []

    doc_path = Path(directory)
    if not doc_path.exists():
        print(f"Documents directory '{directory}' not found. Creating it...")
        doc_path.mkdir(parents=True, exist_ok=True)
        return documents

    for ext in supported_extensions:
        documents.extend(doc_path.glob(f"*{ext}"))

    return [str(doc) for doc in documents]

def main():
    """Main function to process documents."""
    import argparse

    parser = argparse.ArgumentParser(description="Docling Document Processor")
    parser.add_argument('--ocr', action='store_true', help='Enable OCR for text extraction')
    parser.add_argument('--documents-dir', default='documents', help='Directory containing documents to process')
    parser.add_argument('--output-dir', default='output', help='Directory to save output files')
    args = parser.parse_args()

    print("=" * 60)
    print("Docling Document Processor")
    if args.ocr:
        print("OCR Mode: ENABLED")
    else:
        print("OCR Mode: DISABLED (use --ocr to enable)")
    print("=" * 60)
    print()

    documents_dir = args.documents_dir
    output_dir = args.output_dir
    use_ocr = args.ocr

    documents = find_documents(documents_dir)

    if documents:
        print(f"Found {len(documents)} document(s) to process:")
        for doc in documents:
            print(f"  - {doc}")
        print()

        for doc_path in documents:
            process_document(doc_path, output_dir, use_ocr)
    else:
        print(f"No documents found in '{documents_dir}' directory.")
        print("You can add documents to process or use the sample URL processing.\n")

        print("Processing sample document from URL...")
        sample_url = "https://arxiv.org/pdf/2408.09869"
        process_url(sample_url, output_dir, use_ocr)

    print("=" * 60)
    print("Processing complete!")
    print(f"Output files saved in '{output_dir}' directory")
    print("=" * 60)

if __name__ == "__main__":
    main()