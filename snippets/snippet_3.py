import time
events = []
while True:
    job = client.fine_tuning.jobs.retrieve(job.id)
    events.extend(client.fine_tuning.jobs.list_events(job.id, limit=50).data)
    if job.status in ("succeeded", "failed", "cancelled"):
        break
    time.sleep(30)

# Extrae train_loss de los eventos
import json
losses = [
    json.loads(e.data) for e in events
    if e.data and "train_loss" in e.data
]