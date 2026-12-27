# Meeting Minutes Generator

Generate structured minutes, decisions, action items and open questions from a transcript.

## Setup
Python 3.10+ required. Default AI backend is local Ollama.

```bash
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
ollama pull qwen2.5:7b
python main.py --help
```

Optional environment configuration (PowerShell):
```powershell
$env:AI_BASE_URL="http://localhost:11434/v1"
$env:AI_MODEL="qwen2.5:7b"
$env:AI_API_KEY="ollama"
```
For another OpenAI-compatible endpoint, set these variables to its URL, model and key.
Never commit API keys, private documents, or meeting transcripts.


## License
MIT
