from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "chave_secreta_detetive"  # Necessário para salvar o progresso na sessão

# Dados do caso: Suspeitos, perguntas e respostas
SUSPEITOS = {
    "curador": {
        "nome": "Dr. Arthur (Curador do Museu)",
        "cargo": "Responsável pela exposição",
        "perguntas": {
            "alibi": "Eu estava no meu escritório revisando documentos até às 22h. O segurança me viu sair.",
            "seguranca": "As câmeras do salão principal estavam em manutenção ontem à noite. Apenas eu e a restauradora sabíamos disso.",
            "diamante": "O Diamante Estrela Azul vale milhões. A vitrine só abre com uma chave magnética que fica no meu cofre."
        }
    },
    "restauradora": {
        "nome": "Clara (Restauradora de Arte)",
        "cargo": "Especialista em joias antigas",
        "perguntas": {
            "alibi": "Saí do museu às 20h em ponto para jantar com uma amiga. Tenho a nota fiscal do restaurante.",
            "seguranca": "Não sei nada sobre as câmeras. Eu só cuido da limpeza das peças durante o dia.",
            "diamante": "Examinei o diamante ontem à tarde. Ele estava perfeito na vitrine quando fui embora."
        }
    },
    "seguranca": {
        "nome": "Marcos (Segurança Noturno)",
        "cargo": "Vigia do turno da noite",
        "perguntas": {
            "alibi": "Fiz minha ronda normal. Vi o Dr. Arthur sair apressado às 22h carregando uma maleta pesada.",
            "seguranca": "As câmeras funcionam perfeitamente! Eu mesmo olhei os monitores a noite toda e ninguém entrou no salão.",
            "diamante": "Quando chequei a vitrine à meia-noite, o diamante já tinha sumido, mas o vidro não estava quebrado."
        }
    }
}

CULPADO_REAL = "seguranca"  # Ele mentiu sobre as câmeras estarem funcionando!

@app.route("/", methods=["GET", "POST"])
def index():
    # Inicia um novo jogo se não houver sessão ativa
    if "perguntas_restantes" not in session:
        session["perguntas_restantes"] = 4
        session["historico"] = []
        session["resultado"] = None

    if request.method == "POST":
        acao = request.form.get("acao")

        if acao == "reiniciar":
            session.clear()
            return redirect(url_for("index"))

        elif acao == "interrogar" and session["perguntas_restantes"] > 0 and not session["resultado"]:
            suspeito_id = request.form.get("suspeito")
            topico = request.form.get("topico")

            suspeito = SUSPEITOS[suspeito_id]
            resposta = suspeito["perguntas"][topico]

            session["perguntas_restantes"] -= 1
            session["historico"].append({
                "suspeito": suspeito["nome"],
                "pergunta": topico.capitalize(),
                "resposta": resposta
            })
            session.modified = True

        elif acao == "acusar" and not session["resultado"]:
            acusado = request.form.get("acusado")
            if acusado == CULPADO_REAL:
                session["resultado"] = "vitoria"
            else:
                session["resultado"] = "derrota"
            session.modified = True

    return render_template(
        "index.html",
        suspeitos=SUSPEITOS,
        perguntas_restantes=session["perguntas_restantes"],
        historico=session["historico"],
        resultado=session["resultado"]
    )

if __name__ == "__main__":
    app.run(debug=True)