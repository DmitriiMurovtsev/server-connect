import ssl
import asyncio
import websockets
import pyttsx3
import logging

# Включаем отладку только для websockets
logging.basicConfig(level=logging.INFO)
websockets_logger = logging.getLogger('websockets')
websockets_logger.setLevel(logging.DEBUG)

ssl_context = ssl.create_default_context()
ssl_context.check_hostname = False
ssl_context.verify_mode = ssl.CERT_NONE


def speak(text: str):
    engine = pyttsx3.init()
    engine.setProperty('rate', 210)
    engine.setProperty('volume', 1.0)
    engine.say(text)
    engine.runAndWait()
    # engine не закрывается явно, но при выходе из функции освободится

async def listen_and_speak(uri: str):
    try:
        speak("Подключение к серверу...")

        cookies = "access_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzU0MjY2MjEyLCJpYXQiOjE3NTQyMDUzOTIsImp0aSI6IjgyZmRhMzAxYTQ2YTRiNjFhNGNjNjMzN2IwMTE3ODM5IiwidXNlcl9pZCI6MX0.w0N2Y2GTVwG8inPuXcdp357ReDoc4UofmEDCUVn87G8; a=True; csrftoken=gVhGY17cbtpz26hJyJputqLLQTBvXq7O; sessionid=zm8weeta9hdxrsawqu7boxtlvb0wo7m7; p=False; m=False; i=1"

        extra_headers = {
            "Cookie": cookies
        }        

        # Выводим заголовки для отладки
        print(f"Отправляемые заголовки: {extra_headers}")
        print(f"URI: {uri}")

        # Пробуем подключение без куки для начала
        async with websockets.connect(uri, ssl=ssl_context, additional_headers=extra_headers) as websocket:
            speak("Подключено к серверу")

            while True:
                message = await websocket.recv()
                print(f"{message}")
                speak(message)

    except Exception as e:
        print(f"Ошибка подключения или получения сообщения: {e}")
        speak(f"Ошибка: {e}")

if __name__ == "__main__":
    uri = "wss://app.insfamily.ru:8001/ws/messages/?token=X9v1s8FqZeL4JhNy7KD-3UtOabR2pVMd"
    print("Запуск клиента...")
    asyncio.run(listen_and_speak(uri))
