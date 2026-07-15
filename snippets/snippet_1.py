from openai import OpenAI
client = OpenAI()

file = client.files.create(
    file=open("soporte_train.jsonl", "rb"),
    purpose="fine-tune"
)
print(file.id)  # 'file-abc123...'