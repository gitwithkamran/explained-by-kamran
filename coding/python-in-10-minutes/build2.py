import json, os, sys
sys.path.insert(0, "../../tools")
os.environ["EBK_THEME"] = "coding"
from vidkit import build2, qa, qa_speech

m = {x["name"]: x["t"] for x in json.load(open("marks.json"))}
def clip(k, en, es, zoom=1.06): return dict(kind="clip", src=(m[k + "_type"] - 0.3, m[k + "_done"]), zoom=zoom, en=en, es=es)
def scene(s, k, en, es): return dict(kind="manim", scene=s, key=k, en=en, es=es)

SEG = [
  scene("S1Title", "s1",
    "Python in ten minutes. Python is the most popular programming language in the world, and by the end of this video you will write a real program that totals a shopping cart and adds V A T. No installation needed.",
    "Python en diez minutos. Al final de este video escribirás un programa real que suma un carrito y añade el IVA. Sin instalar nada."),
  scene("S2Why", "s2",
    "Why Python? It powers A I apps, data work and Excel automation, websites and A P Is, and scripts that automate boring tasks. And it reads almost like English.",
    "¿Por qué Python? Se usa en apps de IA, datos, automatización de Excel, webs y APIs. Y se lee casi como inglés."),
  clip("variables",
    "Lesson one: variables. I'm typing real Python in a free browser playground. A variable is a name that stores a value. When I run it, Python prints Ana, twenty five, nineteen point nine nine and True. And type tells us twenty five is an int and nineteen point nine nine is a float.",
    "Lección uno: variables. Una variable es un nombre que guarda un valor. Python imprime Ana, 25, 19.99 y True."),
  scene("S3Variables", "s3",
    "Think of variables as labelled boxes. Name holds text, called a string. Age holds a whole number, an int. Price holds a decimal, a float. And is student holds True or False, a boolean.",
    "Piensa en las variables como cajas con etiqueta: texto (str), número entero (int), decimal (float) y verdadero o falso (bool)."),
  clip("lists",
    "Lesson two: lists. A list keeps several items in order, inside square brackets. fruits zero gives apple. Append adds kiwi to the end. And len tells us the list now has four items.",
    "Lección dos: listas. Una lista guarda varios elementos en orden. fruits[0] da apple, append añade kiwi y len dice que hay cuatro."),
  scene("S4Lists", "s4",
    "Here is the key idea: positions start at zero, not one. Apple is at position zero. When we append kiwi, it lands at the end, at position three, and the length becomes four.",
    "La idea clave: las posiciones empiezan en cero. Apple está en la posición cero; kiwi entra al final, en la posición tres."),
  clip("ifelse",
    "Lesson three: if and else, how programs make decisions. If age is eighteen or more, print you can vote. Otherwise, print not yet. Age is seventeen, so Python prints: not yet, wait one year. Notice the indentation: those four spaces tell Python what belongs inside the if.",
    "Lección tres: if y else, cómo decide un programa. La edad es 17, así que Python imprime: not yet, wait 1 year. La sangría de cuatro espacios es importante."),
  scene("S5If", "s5",
    "Picture it as a fork in the road. Python checks the condition, age greater than or equal to eighteen. It's False, so it takes the else path.",
    "Imagínalo como un cruce de caminos: Python comprueba la condición; es falsa, así que toma el camino del else."),
  clip("loops",
    "Lesson four: loops. A for loop repeats code once for every item in a list. Three fruits, so it prints three lines: I like apple, I like banana, I like mango.",
    "Lección cuatro: bucles. Un bucle for repite el código para cada elemento: imprime tres líneas, una por fruta."),
  scene("S6Loop", "s6",
    "The loop moves through the list one item at a time, and runs the same line for each one. That's how you process a hundred or a million items with three lines of code.",
    "El bucle recorre la lista elemento a elemento y ejecuta la misma línea para cada uno."),
  clip("functions",
    "Lesson five: functions. With def we create a reusable machine called add V A T. It multiplies the price by one point two one and rounds to two decimals. A hundred becomes one hundred twenty one, and nineteen point nine nine becomes twenty four point one nine.",
    "Lección cinco: funciones. Con def creamos add_vat, que multiplica por 1,21 y redondea. 100 da 121.0 y 19.99 da 24.19."),
  scene("S7Function", "s7",
    "A function is like a machine. A value goes in, the same steps run every time, and a result comes out. Write it once, use it everywhere.",
    "Una función es como una máquina: entra un valor, se aplican los mismos pasos y sale un resultado."),
  clip("project",
    "Now the mini project, using everything together. A list of prices in a shopping cart, a loop that adds them up, and our function for V A T. Run it: subtotal twenty three point seven four, and with twenty one percent V A T, twenty eight point seven three. That's a real program.",
    "Mini proyecto: una lista de precios, un bucle que los suma y nuestra función de IVA. Subtotal 23.74; con IVA del 21 %, 28.73.", zoom=1.08),
  scene("S8Recap", "s8",
    "You now know the five basics of Python: variables, lists, if and else, loops and functions. The free playground and all the code are linked in the description, so practise right now. Next, I'll explain what A I really is. Subscribe for one concept, one video, explained simply.",
    "Ya conoces las cinco bases de Python. El playground gratis y el código están en la descripción. Próximo video: qué es la IA. Suscríbete."),
]
OUT = "Python_in_10_Minutes_Explained_by_Kamran"
music = sys.argv[1] if len(sys.argv) > 1 else None
build2(SEG, OUT, music=music)
qa(OUT + ".mp4"); qa_speech(OUT + ".mp4", SEG, json.load(open("build/segment_starts.json")))
