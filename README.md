# AgentCRM-AI-Support-Agent


Rank support articles using TF-IDF cosine similarity. Draft a cited reply or route uncertain and ambiguous tickets to a person.

## Run the examples and tests

Python 3.11+ with the standard library. From the repository root run

```sh
python -m doctest -v examples.txt
```

## Example session

```pycon
>>> from agent import *
>>> a = Agent({"KB1": ("export invoice", "Open Billing and select Export."), "KB2": ("export contacts", "Open Contacts and select Export.")})
>>> a.draft("Export invoice!")
{'route': 'review', 'article': 'KB1', 'reply': 'Open Billing and select Export.'}
>>> a.draft("export")
{'route': 'human', 'reason': 'ambiguous'}
>>> a.draft("change timezone")
{'route': 'human', 'reason': 'low similarity'}
>>> Agent({}).draft("")
{'route': 'human', 'reason': 'low similarity'}
```

## Design and limits

This is an offline retrieval agent. Scores are similarities, not probabilities. Use reviewed answers and a separate article index per tenant. No messages are sent.

This standalone engineering demo runs without a Salesforce org.
