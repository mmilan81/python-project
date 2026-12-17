import os
import sys
import asyncio
import uvicorn

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

if __name__ == "__main__":
    porta = int(os.environ.get("PORT", 8000))
    uvicorn.run("server:app", host="0.0.0.0", port=porta)