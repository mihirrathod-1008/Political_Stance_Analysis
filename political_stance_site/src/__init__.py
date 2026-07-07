"""
This package contains helper modules for the Political Stance Prediction project.
Modules:
    stance_model.py      - handles model loading and prediction
    tweet_scraper.py     - scrapes tweet engagement data
    text_utils.py        - processes input text, detects political figures
    political_figures.py - stores political figure name lists
"""

from .stance_model import predict_stance as get_stance
from .tweet_scraper import fetch_tweet_stats
from .text_utils import clean_text, detect_figure
