# src/features.py
import ast
import re
from tree_sitter import Language, Parser
import numpy as np
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

# Load once
PYTHON_LANGUAGE = Language('build/my-languages.so', 'python')  # Build tree-sitter lang first
parser = Parser()
parser.set_language(PYTHON_LANGUAGE)

tokenizer = AutoTokenizer.from_pretrained("Salesforce/codegen-350M-mono")
model = AutoModelForCausalLM.from_pretrained("Salesforce/codegen-350M-mono")

def extract_features(code: str, language="python") -> dict:
    features = {}

    # Basic stats
    lines = code.splitlines()
    features["line_count"] = len(lines)
    features["char_count"] = len(code)
    features["avg_line_length"] = features["char_count"] / max(1, features["line_count"])

    # Comment ratio & style
    comments = re.findall(r'#.*', code)  # Python-style; adjust per lang
    features["comment_ratio"] = len(comments) / max(1, len(lines))
    features["has_todo"] = 1 if any("TODO" in c.upper() for c in comments) else 0
    features["comment_entropy"] = len(set("".join(comments))) / max(1, len("".join(comments)))  # Low = repetitive = AI-ish

    # AST-based (more robust than regex)
    try:
        tree = parser.parse(bytes(code, "utf8"))
        features["ast_node_count"] = len(tree.root_node.children_recursive)
        # Add more: depth, branching factor, etc. (implement traversal)
    except:
        features["ast_node_count"] = 0

    # Perplexity proxy (AI code often lower perplexity = more predictable)
    inputs = tokenizer(code, return_tensors="pt", truncation=True, max_length=512)
    with torch.no_grad():
        outputs = model(**inputs, labels=inputs["input_ids"])
        loss = outputs.loss
        features["perplexity"] = torch.exp(loss).item() if loss is not None else 1.0

    # More tells: variable name entropy, use of list comps vs loops, etc.
    var_names = re.findall(r'\b[a-zA-Z_][a-zA-Z0-9_]*\b', code)  # crude
    if var_names:
        features["var_name_entropy"] = -sum(p * np.log2(p) for p in np.unique(var_names, return_counts=True)[1]/len(var_names))

    return features
