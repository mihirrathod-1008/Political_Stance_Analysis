# src/text_utils.py
"""
Utility functions for text preprocessing and political figure detection.
"""

try:
    # Relative import (when run as part of the package)
    from .political_figures import FIGURES
except ImportError:
    # Fallback absolute import (when run directly)
    import sys, os
    sys.path.append(os.path.dirname(__file__))
    from political_figures import FIGURES


def clean_text(text: str) -> str:
    """Clean and normalize the input text."""
    return text.lower().strip()


def detect_figure(text: str) -> str:
    """
    Detect which political figure is mentioned in the text.
    Supports both full and partial name detection.
    """
    text_lower = clean_text(text)

    # Create name mapping for partial detection
    name_map = {
    "modi": "Narendra Modi",
    "rahul": "Rahul Gandhi",
    "kejriwal": "Arvind Kejriwal",
    "adityanath": "Yogi Adityanath",  
    "yogi": "Yogi Adityanath",
    "mamata": "Mamata Banerjee",
    "amit": "Amit Shah",
    "sonia": "Sonia Gandhi",
}


    # Check for partial name matches first
    for key, full_name in name_map.items():
        if key in text_lower:
            return full_name

    # Fallback: check full names in FIGURES
    for name in FIGURES:
        if name.lower() in text_lower:
            return name

    return "Unknown"


# ✅ Direct test mode
if __name__ == "__main__":
    print("Testing detect_figure()...\n")

    examples = [
        "Modi is working on new reforms.",
        "Rahul gave a speech in Delhi.",
        "Kejriwal criticized the policy.",
        "Adityanath launches a new scheme.",
        "No politician mentioned here."
    ]

    for t in examples:
        print(f"Text: {t}")
        print(f"Detected Figure: {detect_figure(t)}\n")
