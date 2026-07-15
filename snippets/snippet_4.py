resp = client.chat.completions.create(
    model=job.fine_tuned_model,
    messages=[{"role": "user", "content": "¿Cómo cambio mi dirección de envío?"}]
)
print(resp.choices[0].message.content)