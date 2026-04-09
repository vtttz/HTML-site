import random
from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
    <html>
        <head>
            <title>Página Eskeletikal</title>
        </head>
        <body style="text-align:center; font-family: Arial;">
            <h1>Bem-vindo!</h1>
            <p>Clique no botão abaixo para ver uma curiosidade bem esqueletica:</p>

            <a href="/curiosidades">
                <button style="padding:10px 20px; font-size:16px;">
                    Ver Curiosidade
                </button>
            </a>

            <!-- BOTÃO SECRETO (quase invisível) -->
            <a href="/segredo">
                <button style="
                    position:absolute;
                    bottom:5px;
                    right:5px;
                    opacity:0.05;
                    font-size:10px;
                ">
                    ?
                </button>
            </a>

        </body>
    </html>
    """

@app.route("/curiosidades")
def curiosidades():
    fatos = [
        "O polvo tem três corações.",
        "A luz do Sol leva cerca de 8 minutos para chegar à Terra.",
        "O cérebro humano possui aproximadamente 86 bilhões de neurônios.",
        "A água pode ferver e congelar ao mesmo tempo em condições específicas (ponto triplo).",
        "O maior deserto do mundo é a Antártida, não o Saara.",
        "Os tubarões existem há mais tempo que as árvores.",
        "O som viaja mais rápido na água do que no ar.",
        "A Torre Eiffel pode crescer até 15 cm no verão devido ao calor."
    ]

    fato = random.choice(fatos)

    return f"""
    <html>
        <head>
            <title>Curiosidade</title>
        </head>
        <body style="text-align:center; font-family: Arial;">
            <h1>Curiosidade</h1>
            <p style="font-size:20px;">{fato}</p>

            <br><br>

            <a href="/">
                <button style="padding:10px 20px; font-size:16px;">
                    Voltar para Início Eskeletico
                </button>
            </a>
        </body>
    </html>
    """

# 🔥 ROTA SECRETA
@app.route("/segredo")
def segredo():
    caracteres = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    codigo = "".join(random.choice(caracteres) for _ in range(10))

    return f"""
    <html>
        <head>
            <title>Área Secreta</title>
        </head>
        <body style="text-align:center; font-family: Arial; background-color:black; color:lime;">
            <h1> Área Secreta Desbloqueada</h1>
            <p>Você encontrou o segredo eskeletico...</p>

            <h2 style="margin-top:30px;">Código Secreto:</h2>
            <p style="font-size:25px;">{codigo}</p>

            <br><br>

            <a href="/">
                <button style="padding:10px 20px;">
                    Fugir daqui
                </button>
            </a>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
