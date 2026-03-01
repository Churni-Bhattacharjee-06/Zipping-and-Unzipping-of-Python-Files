import zipfile
with zipfile.ZipFile("demo.zip","w") as u:
    u.write("1.txt")
    u.write("2.txt")
    u.write("3.txt")
