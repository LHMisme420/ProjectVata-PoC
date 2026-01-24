---
title: Vata Soul Check
emoji: 🔥
colorFrom: blue
colorTo: purple
sdk: gradio          # Use 'gradio' even for Streamlit (HF runs Streamlit via Gradio compatibility layer)
sdk_version: 5.0.0   # Pick a recent Gradio version; check https://pypi.org/project/gradio/ for latest
app_file: app.py
pinned: false
---

# Vata Soul Check

Project Vata demo: Detect "human soul" in code snippets (ML-based scoring: perplexity, AST features, comment entropy, etc.).

Paste code → get soul score 0–100 (higher = more human-like chaos/intent).

Try it out below!
