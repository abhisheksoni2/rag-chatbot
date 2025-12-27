# from nicegui import ui
# import httpx
# import asyncio

# API_URL = "http://localhost:8000"


# @ui.page("/")
# def main():
#     session = ui.input(label="Session ID", value="default")
#     chat_box = ui.column()
#     status = ui.label()

#     async def send_message(message: str):
#         status.text = "Thinking..."
#         chat_box.clear()

#         async with httpx.AsyncClient(timeout=None) as client:
#             async with client.stream(
#                 "POST",
#                 f"{API_URL}/chat/stream",
#                 json={"session_id": session.value, "message": message},
#             ) as response:
#                 output = ""
#                 async for chunk in response.aiter_text():
#                     output += chunk
#                     chat_box.clear()
#                     chat_box.label(output)

#         status.text = ""

#     prompt = ui.input(label="Ask a question")
#     ui.button(
#         "Send",
#         on_click=lambda: asyncio.create_task(send_message(prompt.value)),
#     )


# ui.run()


from nicegui import ui
import httpx
import asyncio

API_URL = "http://localhost:8000"


@ui.page("/")
def main():
    session = ui.input(label="Session ID", value="default")
    status = ui.label()
    chat_box = ui.column()

    async def upload_pdf(file):
        status.text = "Uploading PDF..."
        async with httpx.AsyncClient() as client:
            form = {
                "session_id": session.value,
            }
            files = {
                "file": (file.name, file.content, "application/pdf"),
            }
            resp = await client.post(
                f"{API_URL}/upload/pdf",
                data=form,
                files=files,
            )

        if resp.status_code == 200:
            status.text = "PDF uploaded successfully"
        else:
            status.text = f"Upload failed: {resp.text}"

    async def send_message(message: str):
        status.text = "Thinking..."
        chat_box.clear()

        async with httpx.AsyncClient(timeout=None) as client:
            async with client.stream(
                "POST",
                f"{API_URL}/chat/stream",
                json={
                    "session_id": session.value,
                    "message": message,
                },
            ) as response:
                output = ""
                async for chunk in response.aiter_text():
                    output += chunk
                    chat_box.clear()
                    chat_box.label(output)

        status.text = ""

    ui.upload(
        label="Upload PDF",
        auto_upload=True,
        on_upload=lambda e: asyncio.create_task(upload_pdf(e)),
    )

    prompt = ui.input(label="Ask a question")
    ui.button(
        "Send",
        on_click=lambda: asyncio.create_task(send_message(prompt.value)),
    )


ui.run()
