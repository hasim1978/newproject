# Render Deployment Steps

## 1) Push code to GitHub

Make sure your branch is pushed and visible on GitHub.

## 2) Create a Render Web Service

1. Go to https://render.com and click **New +** -> **Web Service**.
2. Connect your GitHub repository.
3. Use these settings:
   - **Environment**: Python
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
   - **Plan**: Free
4. Add environment variables:
   - `OPENAI_API_KEY=<your key>` (required for real LLM)
   - `OPENAI_MODEL=gpt-4o-mini` (optional default)
   - `MOCK_LLM=false` (set true only for demo/testing without a key)
5. Deploy service and wait until status is live.

## 3) Verify endpoints

Use the generated Render URL:

- `GET /health`
- `POST /summarize`
- `POST /analyze-sentiment`

You can also check Swagger docs at: `https://<render-url>/docs`
