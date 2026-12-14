"""Rank support articles using TF-IDF cosine similarity. Draft a cited reply or route uncertain and ambiguous tickets to a person."""

import re
from collections import Counter
from math import log, sqrt


def tokens(text):
    return Counter(re.findall(r"\w+", text.casefold()))


class Agent:
    def __init__(self, articles):
        """articles maps article IDs to (search text, approved answer)."""
        self.articles = dict(articles)
        docs = {key: tokens(value[0]) for key, value in articles.items()}
        df = Counter(word for doc in docs.values() for word in doc)
        self.idf = {w: 1 + log((1 + len(docs)) / (1 + n)) for w, n in df.items()}
        self.index = {k: self.vector(doc) for k, doc in docs.items()}

    def vector(self, counts):
        weights = {w: n * self.idf.get(w, 1) for w, n in counts.items()}
        norm = sqrt(sum(x*x for x in weights.values())) or 1
        return {w: x / norm for w, x in weights.items()}

    def draft(self, ticket, threshold=.45, margin=.1):
        query = self.vector(tokens(ticket))
        ranked = sorted(((sum(v * doc.get(w, 0) for w, v in query.items()), k)
                         for k, doc in self.index.items()), reverse=True)
        if not ranked or ranked[0][0] < threshold:
            return {"route": "human", "reason": "low similarity"}
        score, key = ranked[0]
        if len(ranked) > 1 and score - ranked[1][0] < margin:
            return {"route": "human", "reason": "ambiguous"}
        return dict(route="review", article=key, reply=self.articles[key][1])
