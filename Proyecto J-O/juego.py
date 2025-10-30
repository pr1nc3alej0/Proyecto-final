# Proyecto Final – Juego en Python # Nombre: [Jorge Alejandro Ortiz Mateo] # Juego: [Memoria] # Fecha: 25/10/2025 # Carrera: Ingeniería en Sistemas
from flask import Flask, render_template_string, session, jsonify, request
import random

app = Flask(__name__)
app.secret_key = 'clave_secreta_para_sesiones'

CARTAS = [
    'https://mario.nintendo.com/static/952b701df4a019bd5ca103dde786eb59/a320e/mario.png',
    'https://purepng.com/public/uploads/large/purepng.com-luigimariofictional-charactervideo-gamefranchisenintendodesigner-1701528624294qfchn.png',
    'https://www.nintendo.com/eu/media/images/08_content_images/games_6/nintendo_switch_7/nswitch_princesspeachshowtime/PrincessPeachShowtime_NotSaved_artwork.png',
    'https://media.tenor.com/PhAQsTJ_7dsAAAAj/princess-daisy-artwork.gif',
    'https://images.wikidexcdn.net/mwuploads/esssbwiki/thumb/d/d5/latest/20220605154942/Bowser_Mario_Party_Superstars.png/1200px-Bowser_Mario_Party_Superstars.png',
    'https://freepngimg.com/save/webp/114667-rosalina-free-transparent-image-hd'
]

@app.route('/')
def principal():
    cartas = CARTAS * 2
    random.shuffle(cartas)
    session['cartas'] = cartas
    session['aciertos'] = []
    return render_template_string(HTML_JUEGO)

@app.route('/cartas')
def obtener_cartas():
    return jsonify(session['cartas'])

@app.route('/verificar', methods=['POST'])
def verificar():
    data = request.get_json()
    i1, i2 = data['i1'], data['i2']
    cartas = session['cartas']
    if cartas[i1] == cartas[i2]:
        session['aciertos'].append(i1)
        session['aciertos'].append(i2)
        return jsonify({'match': True, 'carta': cartas[i1]})
    else:
        return jsonify({'match': False})


HTML_JUEGO = """
<!DOCTYPE html>
<html>
<head>
    <title>Juego de Memoria</title>
    <style>
        body {
            font-family: sans-serif;
            text-align: center;
            background-image: url('https://images.wikidexcdn.net/mwuploads/esssbwiki/thumb/8/8c/latest/20180819012353/3D_Land_SSBU.jpg/1200px-3D_Land_SSBU.jpg');
            background-size: cover;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }
        h1 {
            color: #333;
            font-family: 'SUPERMABROZ', sans-serif;
            font-size: 48px;
        }
        .tablero {
            display: grid;
            grid-template-columns: repeat(4, 150px);
            gap: 30px;
            justify-content: center;
            margin-top: 30px;
        }
        .carta {
            width: 150px;
            height: 150px;
            font-size: 40px;
            background: white;
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            box-shadow: 0 0 5px rgba(0,0,0,0.2);
            background-image: url('https://i.pinimg.com/736x/5f/81/40/5f814001166bc65fc6ddb34c9d4165d3.jpg');
            background-size: cover;
        }
        #pantalla-inicio {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background-image: url('https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/5298bac0-b8bf-4c80-af67-725c1272dbb0/de2z3dr-0292e54c-154a-4639-8574-ee76c0b97e28.jpg?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7InBhdGgiOiIvZi81Mjk4YmFjMC1iOGJmLTRjODAtYWY2Ny03MjVjMTI3MmRiYjAvZGUyejNkci0wMjkyZTU0Yy0xNTRhLTQ2MzktODU3NC1lZTc2YzBiOTdlMjguanBnIn1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmZpbGUuZG93bmxvYWQiXX0.tuEBbW4W4pUBF6kbB01LUaG6_1lI38A2y-QKGu2gjSU');
            background-size: cover;       
            background-position: center;    
            background-repeat: no-repeat;    
            background-attachment: fixed;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            color: Red;
            font-size: 100px;
            text-align: center;
            font-family: SUPERMABROZ
        }
        #btn-iniciar {
            padding: 15px 30px;
            font-size: 22px;
            font-family: SUPERMABROZ;
            border-radius: 12px;
             background-image: url('https://i.pinimg.com/736x/5f/81/40/5f814001166bc65fc6ddb34c9d4165d3.jpg');
            color: white;
            border: none;
            cursor: pointer;
        }
    </style>
</head>
<body>

    <div id="pantalla-inicio">
        <b  font-family: SUPERMABROZ>Juego de Memoria</b> 
        <br><br>
        <button id="btn-iniciar"> Iniciar Juego</button>
    </div>

    <h1  >Juego de Memoria</h1> 
    <div id="mensaje-ganar" style="
        display:none;
        position: fixed;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        background: rgba(0,0,0,0.7);
        color: white;
        font-size: 40px;
        padding: 40px 60px;
        border-radius: 20px;
        z-index: 999;
    ">
        ¡GANASTE! 
        <button id="reiniciar" style="
            margin-top: 20px;
            padding: 10px 20px;
            font-size: 18px;
            border-radius: 10px;
            cursor: pointer;
        ">Reiniciar</button>
    </div>

    <audio id="musica-fondo" src="{{ url_for('static', filename='musica.mp3') }}" autoplay loop></audio>
    <div class="tablero" id="tablero"></div>
   
    <script>
        let cartas = [];
        let seleccion = [];
        let bloqueadas = [];

        async function cargarCartas() {
            const res = await fetch('/cartas');
            cartas = await res.json();
            const tablero = document.getElementById('tablero');
            tablero.innerHTML = '';
            cartas.forEach((c, i) => {
                const div = document.createElement('div');
                div.className = 'carta';
                div.dataset.index = i;
                div.onclick = () => seleccionar(i, div);
                div.innerHTML = '<img src="' + c + '" style="display:none;width:100%;height:100%;">';
                tablero.appendChild(div);
            });
        }

        async function seleccionar(i, div) {
            if (bloqueadas.includes(i) || seleccion.length === 2) return;
            div.querySelector('img').style.display = 'block';
            seleccion.push({ i, div });
            if (seleccion.length === 2) {
                const [c1, c2] = seleccion;
                const res = await fetch('/verificar', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({ i1: c1.i, i2: c2.i })
                });
                const data = await res.json();
                if (data.match) {
                    bloqueadas.push(c1.i, c2.i);
                } else {
                    setTimeout(() => {
                        c1.div.querySelector('img').style.display = 'none';
                        c2.div.querySelector('img').style.display = 'none';
                    }, 800);
                }
                if (bloqueadas.length === cartas.length) {
                    setTimeout(() => {
                        document.getElementById('mensaje-ganar').style.display = 'block';
                    }, 500);
                }
                seleccion = [];
            }
        }

        document.getElementById('reiniciar').addEventListener('click', () => {
            document.getElementById('mensaje-ganar').style.display = 'none';
            cargarCartas();
            seleccion = [];
            bloqueadas = [];
        });

        document.body.addEventListener('click', () => {
            const musica = document.getElementById('musica-fondo');
            if (musica.paused) musica.play();
        });

        document.addEventListener('DOMContentLoaded', function() {
            const pantallaInicio = document.getElementById('pantalla-inicio');
            const botonIniciar = document.getElementById('btn-iniciar');
            botonIniciar.addEventListener('click', () => {
                pantallaInicio.style.display = 'none';
                cargarCartas();
            });
        });
    </script>

</body>
</html>
"""

if __name__ == '__main__':
    app.run(debug=True)
