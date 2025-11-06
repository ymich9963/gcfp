from PyQt6.QtWidgets import QApplication

app = QApplication([])
clipboard = app.clipboard()
mime_data = clipboard.mimeData()

# Check for URLs (file paths are encoded as URLs)
if mime_data.hasUrls():
    file_paths = [url.toLocalFile() for url in mime_data.urls()]
    for path in file_paths:
        print(path)
else:
    print("None")
