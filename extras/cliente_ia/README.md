# Cliente con registro

[`cliente.py`](cliente.py) pide la respuesta a un modelo de OpenAI y deja una línea JSON por llamada: fecha, modelo, duración, tokens y estado. De la petición guarda solo su huella, así que el registro no contiene datos.

```python
from openai import OpenAI
from extras.cliente_ia.cliente import ClienteConRegistro

ia = ClienteConRegistro(OpenAI(max_retries=4), "gpt-6-luna", "registro.jsonl")
print(ia.responder("Resume estos recuentos: Web 120, App 80"))
```

Los reintentos los hace la biblioteca de OpenAI. Las [pruebas](../../tests/test_cliente_ia.py) simulan un servidor que falla dos veces y no gastan saldo.
