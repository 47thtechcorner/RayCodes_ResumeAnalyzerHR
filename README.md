# Local Resume Summarizer 🚀

A private, secure, and offline HR tool to instantly summarize applicant resumes and extract core metrics using local LLMs.

## 🛠️ Stack
- **Languages:** Python 3.12+
- **AI Engine:** [Ollama](https://ollama.com/) running `qwen3.5:4b`
- **Libraries:** `ollama`, `python-docx`, `PyPDF2`

## ⚙️ Setup
1. **Install Ollama:** Follow instructions at [ollama.com](https://ollama.com).
2. **Pull the Model:**
   ```bash
   ollama pull qwen3.5:4b
   ```
3. **Install Dependencies:**
   ```bash
   pip install ollama python-docx PyPDF2
   ```

## 🚀 Run Instructions
1. Place your resumes (`.txt`, `.pdf`, `.docx`) in the same folder as `hr.py`.
2. Run the script:
   ```bash
   python hr.py
   ```

## 🎯 Use Cases
- **HR Privacy:** Process sensitive candidate data entirely offline.
- **Speed:** Batch process dozens of resumes in seconds/minutes without API latency.
- **Accuracy:** Extract core skills and years of experience from messy/disorganized formatting.

## 🔮 Future Additions
- **Batch CSV Export:** Save extracted summaries directly to a spreadsheet.
- **Ranking System:** Score candidates against a specific job description.
- **Web UI:** Simple dashboard for easier file management.
