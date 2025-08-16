#!/usr/bin/env python3
"""
AI Helpdesk Reply Generator (offline)
Usage:
  python main.py --file ticket.txt --input "Voice: friendly, concise"
"""
import argparse, requests, os, sys

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434/api/generate")
MODEL = "llama3.2:4b"
TIMEOUT = 180

def run_llama(prompt):
    r = requests.post(OLLAMA_URL, json={"model": MODEL, "prompt": prompt, "stream": False}, timeout=TIMEOUT)
    r.raise_for_status()
    return r.json().get("response","").strip()

def build_prompt(ticket_text, voice="friendly, concise"):
    return (
        "You are a customer support reply generator.\n"
        f"Tone/voice: {voice}\n"
        "Write a professional reply including: empathy line, steps to replicate/fix, next action, and closing.\n\n"
        f"Ticket:\n{ticket_text}\n\nRespond with the reply only."
    )

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--file", "-f")
    p.add_argument("--input", "-i", help="Ticket text or 'Voice: ...' + ticket")
    p.add_argument("--voice", help="Tone/voice override", default=None)
    args = p.parse_args()
    content = args.input or ""
    if args.file:
        try:
            with open(args.file, "r", encoding="utf-8") as fh:
                content = (content + "\n" if content else "") + fh.read()
        except Exception as e:
            print("Error:", e, file=sys.stderr); sys.exit(1)
    if not content.strip():
        print("Provide --input or --file", file=sys.stderr); sys.exit(1)
    voice = args.voice or "friendly, concise"
    print(run_llama(build_prompt(content, voice)))

if __name__ == "__main__":
    main()
