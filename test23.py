import requests
try:
    data = {"prompt": "What is the capital of France?"}
    res = requests.get("http://192.168.1.2:11434/api/generate", json={"model": "llama3.2", "message": [{"role": "user", "content": "Why is the sky blue?"}]})
    print(res.json())
except requests.RequestException as e:
    print(f"Error: {e}")