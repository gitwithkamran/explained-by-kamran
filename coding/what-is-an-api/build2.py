import json, sys
sys.path.insert(0, "../../tools")
from vidkit import build2

m = {x["name"]: x["t"] for x in json.load(open("marks.json"))}
SEG = [
  dict(kind="manim", scene="S1Title", key="s1",
       en="What is an API? You hear this word everywhere in tech. In the next two minutes you will understand it, and see a real one working live.",
       es="¿Qué es una API? Oyes esta palabra en todas partes. En dos minutos la entenderás y verás una funcionando en directo."),
  dict(kind="manim", scene="S2Waiter", key="s2",
       en="Think of a restaurant. You never walk into the kitchen. You give your order to the waiter, the waiter takes it to the kitchen, and brings back exactly what you asked for. In software, the waiter is the A P I. It stands for Application Programming Interface: a way for one program to ask another program for something.",
       es="Piensa en un restaurante. No entras en la cocina: das tu pedido al camarero, él lo lleva a la cocina y te trae lo que pediste. En software, el camarero es la API: una forma de que un programa le pida algo a otro."),
  dict(kind="clip", src=(0.3, m["demo"] - 0.2), zoom=1.12,
       en="This is a real weather A P I. I typed one web address with Valencia's coordinates, and the server answered with raw data: the current temperature and wind speed. No buttons, no design. Just data with names.",
       es="Esta es una API real del tiempo. Escribí una dirección web con las coordenadas de Valencia y el servidor respondió con datos: temperatura y viento actuales."),
  dict(kind="clip", src=(m["demo"], m["call_london"] - 1.5), zoom=1.06,
       en="Now a tiny app uses that same A P I. When I press send, it builds the request on the left, the server sends JSON back on the right, and the app turns it into a clean weather card. This is live data, right now.",
       es="Ahora una pequeña app usa esa misma API. Al pulsar enviar, crea la petición a la izquierda, el servidor devuelve JSON a la derecha y la app lo convierte en una tarjeta del tiempo. Son datos en directo."),
  dict(kind="clip", src=(m["call_london"] - 1.5, m["end"]), zoom=1.1,
       en="Change one parameter, the city, and the same A P I returns London's weather instead. Same waiter, different order.",
       es="Cambia un parámetro, la ciudad, y la misma API devuelve el tiempo de Londres. El mismo camarero, otro pedido."),
  dict(kind="manim", scene="S3Anatomy", key="s3",
       en="Every A P I call has four parts. A method, like GET, which means give me data. A U R L, the address of the service. Parameters, the details of your order. And the response, usually JSON: data with names, like temperature, followed by its live value.",
       es="Toda llamada a una API tiene cuatro partes: el método, como GET; la URL, la dirección del servicio; los parámetros, los detalles del pedido; y la respuesta, normalmente en JSON."),
  dict(kind="manim", scene="S4Everyday", key="s4",
       en="And you use A P Is every day. Your weather app asks a weather A P I. When you pay online, the shop asks a payment A P I. Sign in with Google uses Google's A P I. Maps, flights, and A I chatbots all work the same way.",
       es="Usas APIs todos los días: la app del tiempo, los pagos online, el inicio de sesión con Google, los mapas, los vuelos y los chatbots de IA."),
  dict(kind="manim", scene="S5Outro", key="s5",
       en="So remember: an A P I is a messenger between programs. A request goes in, data comes out. Next, I'll explain Python in ten minutes. Subscribe for one concept, one video, explained simply.",
       es="Recuerda: una API es un mensajero entre programas. Entra una petición, sale información. En el próximo video: Python en diez minutos. Suscríbete."),
]
build2(SEG, "What_is_an_API_Explained_by_Kamran", music=(sys.argv[1] if len(sys.argv) > 1 else None))
