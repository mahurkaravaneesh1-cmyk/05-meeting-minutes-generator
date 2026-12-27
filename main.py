import argparse
from pathlib import Path
from provider import chat

SYSTEM="""You are an accurate meeting secretary. Use only the transcript.
Return Markdown sections: Executive summary, Topics discussed, Decisions,
Action items (owner, task, due date; write Not specified if absent),
Risks/blockers, and Open questions. Never invent owners or dates."""

def main():
    p=argparse.ArgumentParser(); p.add_argument("transcript",nargs="?"); p.add_argument("--output",default="meeting-minutes.md"); a=p.parse_args()
    if a.transcript: text=Path(a.transcript).read_text(encoding="utf-8")
    else:
        print("Paste transcript. Finish with a line containing only END:")
        lines=[]
        while True:
            line=input()
            if line.strip()=="END": break
            lines.append(line)
        text="\n".join(lines)
    if not text.strip(): raise SystemExit("Transcript is empty.")
    try:
        result=chat([{"role":"user","content":"Create meeting minutes from this transcript:\n\n"+text}],SYSTEM,0.2)
        Path(a.output).write_text(result+"\n",encoding="utf-8"); print(result); print("\nSaved:",a.output)
    except RuntimeError as e: raise SystemExit(str(e))
if __name__=="__main__": main()
