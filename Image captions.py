import requests

API_URL = "https://api-inference.huggingface.co/models/nlpconnect/vit-gpt2-image-captioning"
headers = {"Authorization": "Bearer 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"}  
image_path = "example.jpg"

with open(image_path, "rb") as f:
    image_bytes = f.read()

print("🔹 Generating caption...")

response = requests.post(API_URL, headers=headers, data=image_bytes)
result = response.json()

caption = result[0]["generated_text"]
print("\n🖼️  Image Caption:")
print("💬", caption)
