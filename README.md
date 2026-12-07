# Filing research client

Query a local [FinSight](https://github.com/Artic853/finsight) server and save the answer and source excerpts as structured JSON. This repository is the Python client. The search index, simulator and optional model integration live in FinSight.

## Run

Start FinSight in a separate terminal using its [quick start](https://github.com/Artic853/finsight#quick-start). With Python 3.11+ in this repository, run

```bash
python research.py "What was ACME's net interest margin?"
python research.py --json "What did ACME report?" > evidence.json
python -m unittest -v
```

The client uses only the standard library and sends queries to the local service on port 8000. It displays the server’s retrieval mode and sources. The bundled examples are synthetic. Confirm figures against the underlying filings. Without a provider key, FinSight returns excerpts. A configured provider may receive questions and passages, so use sample data for demonstrations.

Exit codes are 0 for success, 1 for service or response errors and 2 for invalid command-line input.
