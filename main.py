import os
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from openai import OpenAI  # ✅ 최신 방식

# OpenAI 클라이언트 생성
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY") or "sk-...")

app = FastAPI()

@app.post("/message")
async def kakao_message(req: Request):
    try:
        data = await req.json()
        user_input = data['userRequest']['utterance']

        gpt_response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "당신은 친절하고 진지한 비서로 응답하면 됩니다."},
                {"role": "user", "content": user_input}
            ],
            max_tokens=100,
            temperature=0.7
        )

        gpt_reply = gpt_response.choices[0].message.content.strip()

    except Exception as e:
        gpt_reply = f"[GPT 오류 발생] {str(e)}"

    response_data = {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                    "simpleText": {
                        "text": gpt_reply
                    }
                }
            ]
        }
    }

    return JSONResponse(content=response_data)

# Render 실행 구문
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
