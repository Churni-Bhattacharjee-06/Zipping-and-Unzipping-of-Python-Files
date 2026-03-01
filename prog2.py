import zipfile
with zipfile.ZipFile("demo.zip","r") as u:
    u.extractall("D:\ZipandUnzip\Extracted")
