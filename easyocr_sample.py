import easyocr
import os
import io
from PIL import Image
import fitz  # PyMuPDF
import numpy as np

# PDFファイルのパス
pdf_path = 'documents/docling-sample-image.pdf'

# 日本語と英語を指定
reader = easyocr.Reader(['ja', 'en'])

# PDFを開く
pdf_document = fitz.open(pdf_path)

print(f"Processing PDF: {pdf_path}")
print(f"Total pages: {len(pdf_document)}")

# 各ページを処理
for page_num in range(len(pdf_document)):
    print(f"\n--- Page {page_num + 1} ---")

    # ページを取得
    page = pdf_document[page_num]

    # ページを画像に変換 (高解像度で)
    mat = fitz.Matrix(2, 2)  # 2倍の解像度
    pix = page.get_pixmap(matrix=mat)

    # PILイメージに変換
    img_data = pix.tobytes("png")
    img = Image.open(io.BytesIO(img_data))

    # numpy配列に変換
    img_np = np.array(img)

    # EasyOCRでテキストを抽出
    results = reader.readtext(img_np)

    # 結果を表示
    if results:
        for (bbox, text, prob) in results:
            if prob > 0.5:  # 信頼度が50%以上のもののみ表示
                print(f"Detected text: {text}, Confidence: {prob:.4f}")
    else:
        print("No text detected on this page")

pdf_document.close()
print("\nPDF processing completed")