"""Support inbox|Draft reply|Match a ticket against the local knowledge base. Review the suggested response or route uncertain matches to a person."""
import json
from pathlib import Path
from agent import Agent

DEFAULTS = dict(ticket="How do I export an invoice?", threshold="0.45")


def execute(ticket, threshold):
    if not 0 < float(threshold) <= 1:
        raise ValueError("Threshold must be in (0, 1]")
    articles = json.loads(Path(__file__).with_name("articles.json").read_text())
    result = Agent(articles).draft(ticket, float(threshold))
    return dict(result, articles_searched=len(articles))
