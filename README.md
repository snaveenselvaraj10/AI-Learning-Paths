# AI Banking Support Assistant

Python 3.11 or 3.12 recommended. In Windows PowerShell, from the extracted folder:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m notebook
```

Open `banking_rag_capstone.ipynb` and run cells in order. Enter your Sarvam key when prompted. First run downloads the embedding model. Live tests and interactive chat are optional. Clear outputs before committing to GitHub. Never commit API keys.

Validation: notebook format and Python syntax checked; dependencies and live API execution not tested. Fictional dataset only.

Vector store: ChromaDB via langchain-chroma. The notebook uses an in-memory collection; restarting the kernel requires rebuilding the index.