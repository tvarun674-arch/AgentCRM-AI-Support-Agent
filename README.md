# AgentCRM-AI-Support-Agent


Rank support articles using TF-IDF cosine similarity. Draft a cited reply or route uncertain and ambiguous tickets to a person.

## Support inbox

Match a ticket against the local knowledge base. Review the suggested response or route uncertain matches to a person.

Start with Python 3.11 or later. No third-party packages are required.

```sh
python server.py
```

Open [the dashboard](http://127.0.0.1:8080) and select **Draft reply**. Set PORT to run multiple projects on separate ports. Each submission calls the same API as this example.

```sh
curl -X POST http://127.0.0.1:8080/api/run -H 'Content-Type: application/json' -d '{"ticket": "How do I export an invoice?", "threshold": "0.45"}'
```

All fields are required strings. Invalid bodies return 400, oversized requests 413, unsupported media types 415 and operation validation errors 422. GET /health checks liveness. GET /metrics reports process-local operation counts and last latency, including queue time. Rejected counts cover operation failures after parsing.

## Container and verification

```sh
docker build -t agentcrm .
docker run --rm -p 127.0.0.1:8080:8080 -v agentcrm-data:/data agentcrm
python -m unittest -v
python -m doctest -v examples.txt
```

The container runs as UID 10001. CI runs both suites, builds the image and checks its HTTP endpoint. Integration tests use a temporary working directory.

## Operating limits

This single-process console serializes operations. Keep the unauthenticated interface on localhost and use synthetic data. Add identity, access controls and a production HTTP server before exposing it to other users. Runtime changes reset on restart.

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
