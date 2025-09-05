import json, requests

BASE = "http://127.0.0.1:50021"
text = "こんにちは、テストです。"
speaker = 2  # 四国めたん ノーマル


# Step1: audio_query
def demo():
    r = requests.post(f"{BASE}/audio_query", params={"text": text, "speaker": speaker})

    r.raise_for_status()
    query = r.json()

    # Step2: synthesis
    r2 = requests.post(
        f"{BASE}/synthesis",
        params={"speaker": speaker},
        data=json.dumps(query),
        headers={"Content-Type": "application/json"},
    )
    r2.raise_for_status()

    with open("voicevox_demo.wav", "wb") as f:
        f.write(r2.content)

    print("生成完毕 -> voicevox_demo.wav")

if __name__ == "__main__":
    demo()
