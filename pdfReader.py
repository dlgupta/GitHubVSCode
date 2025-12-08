%pip install pdfplumber
import pdfplumber
import re
from pyspark.sql import SparkSession

#this code for reading pdf file and converting into spark dataframe




# Initialize Spark session
spark = SparkSession.builder.appName("PDF Reader").getOrCreate()

pdf_path = "/Volumes/deepak_tech/default/samplepdf/DeepakGuptaCV.pdf"   # change your path

pages = []

with pdfplumber.open(pdf_path) as pdf:
    for page_num, page in enumerate(pdf.pages, start=1):
        text = page.extract_text()
        pages.append((page_num, text))
df = spark.createDataFrame(pages, ["page_number", "page_text"])
df.display()