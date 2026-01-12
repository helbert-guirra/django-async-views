import asyncio
import httpx
from time import sleep
from django.http import HttpResponse


# =========================================================
# FUNÇÃO ASSÍNCRONA (NON-BLOCKING)
# =========================================================
# Essa função NÃO trava o servidor.
# Enquanto ela "espera", o Django pode atender outras requisições.
async def http_call_async():
    # Contador apenas para simular demora
    for num in range(1, 6):
        await asyncio.sleep(1)  # NÃO bloqueia
        print(f"Async contador: {num}")

    # Chamada HTTP assíncrona
    async with httpx.AsyncClient() as client:
        response = await client.get("https://httpbin.org")
        print("Async status code:", response.status_code)


# =========================================================
# FUNÇÃO SÍNCRONA (BLOCKING)
# =========================================================
# Essa função TRAVA o servidor enquanto executa.
def http_call_sync():
    # Contador simulando demora
    for num in range(1, 6):
        sleep(1)  # BLOQUEIA
        print(f"Sync contador: {num}")

    # Chamada HTTP síncrona
    response = httpx.get("https://httpbin.org")
    print("Sync status code:", response.status_code)


# =========================================================
# VIEW ASSÍNCRONA (NON-BLOCKING)
# =========================================================
# Responde rápido ao navegador
# O processamento continua em segundo plano
async def async_view(request):
    loop = asyncio.get_event_loop()

    # Dispara a tarefa assíncrona sem bloquear
    loop.create_task(http_call_async())

    return HttpResponse("Non-blocking HTTP request (ASYNC)")


# =========================================================
# VIEW SÍNCRONA (BLOCKING)
# =========================================================
# Só responde depois que tudo termina
def sync_view(request):
    http_call_sync()

    return HttpResponse("Blocking HTTP request (SYNC)")
