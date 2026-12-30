# visitor_count

A small web server that counts how many times its page has been visited.

It is written in Python using the standard library's WSGI server, stores the count in Redis, and runs with Docker Compose.

## How it works

```mermaid
flowchart LR
    browser["Browser"]
    subgraph compose["Docker Compose"]
        web["web container<br/>Python app"]
        redis["redis container<br/>Redis 8"]
        volume[("redis-data volume")]
    end
    browser -->|"localhost:8000"| web
    web -->|"adds 1 to visits (port 6379)"| redis
    redis -->|"saves the count"| volume
```

- **web** serves the page and asks Redis to add one to the count on each visit.
- **redis** stores the count and saves it to a volume, so it survives restarts.

## Run it

You need [Docker](https://docs.docker.com/get-docker/) with Compose.

```bash
git clone https://github.com/thelordofexcellence/visitor_count.git
cd visitor_count
docker compose up --build
```

Then open <http://localhost:8000>. The count goes up each time you load the page.

## Stop it

```bash
docker compose down
```

The count is kept in a Docker volume, so it is still there the next time you start the app. To reset it to zero, delete the volume too:

```bash
docker compose down --volumes
```

## Files

| File | Purpose |
| --- | --- |
| `app.py` | The web server |
| `requirements.txt` | Python dependencies |
| `Dockerfile` | Builds the web server image |
| `compose.yaml` | Runs the web server and Redis together |
