from flask import Flask, render_template_string
import os

app = Flask(__name__)
PORT = int(os.environ.get('PORT', 8000))

@app.route('/')
def home():
    html_content = """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Examen - Automatas I</title>
        <script src="https://cdn.tailwindcss.com"></script>
        <style>
            body {
                font-family: 'Inter', sans-serif;
            }
            .resultado-box {
                white-space: pre-wrap;
                font-family: 'Courier New', monospace;
            }
            .glass-card {
                background: rgba(17, 24, 39, 0.9);
                backdrop-filter: blur(8px);
                box-shadow: 0 0 25px rgba(0,255,255,0.15);
            }
        </style>
    </head>
    <body class="bg-black flex flex-col justify-center items-center min-h-screen p-6 text-blue-300">
        <header class="mb-10 text-center">
            <h1 class="text-4xl font-extrabold text-blue-400 drop-shadow-lg">Examen Final</h1>
            <p class="text-green-300 text-sm mt-2 tracking-widest uppercase">Autómatas I</p>
        </header>

        <main class="glass-card rounded-2xl p-8 w-full max-w-md border border-blue-600">
            <form id="calcForm" class="space-y-5">
                <div>
                    <label for="x" class="block text-lg font-semibold text-blue-200 mb-2">Valor de X:</label>
                    <input type="number" id="x" value="0" required 
                           class="w-full p-3 bg-black border-2 border-green-500 rounded-lg text-blue-200 text-lg focus:outline-none focus:ring-2 focus:ring-green-400 transition">
                </div>

                <div>
                    <label for="y" class="block text-lg font-semibold text-green-200 mb-2">Valor de Y:</label>
                    <input type="number" id="y" value="0" required 
                           class="w-full p-3 bg-black border-2 border-green-500 rounded-lg text-green-200 text-lg focus:outline-none focus:ring-2 focus:ring-green-400 transition">
                </div>

                <button type="submit"
                        class="w-full py-3 mt-4 bg-blue-500 hover:bg-green-600 text-black font-bold text-lg rounded-xl shadow-md transition duration-200 transform hover:scale-[1.02]">
                    Calcular Operaciones
                </button>
            </form>

            <div id="resultContainer" class="hidden mt-8">
                <div class="resultado-box bg-black border border-green-700 text-green-300 p-5 rounded-lg text-sm shadow-inner">
                    <!-- Resultados -->
                </div>
            </div>
        </main>

        <footer class="mt-10 text-xs text-blue-700 text-center">
            © Aplicación de Cálculos – Autómatas I (Autónoma)
        </footer>

        <script>
            const form = document.getElementById('calcForm');
            const xInput = document.getElementById('x');
            const yInput = document.getElementById('y');
            const resultContainer = document.getElementById('resultContainer');
            const resultBox = resultContainer.querySelector('.resultado-box');

            function calculate(event) {
                event.preventDefault(); 
                
                const x0 = parseInt(xInput.value) || 0;
                const y0 = parseInt(yInput.value) || 0;

                const z = x0 * y0 + 10;
                const x_final = x0 + 1;

                const resultadoTexto = `# Resultados de las operaciones:
x  = ${x0}
y  = ${y0}

z = x * y + 10
z = ${z}

x = x + 1
x = ${x_final}`;

                resultBox.textContent = resultadoTexto;
                resultContainer.classList.remove('hidden');
            }

            form.addEventListener('submit', calculate);
        </script>
    </body>
    </html>
    """
    return render_template_string(html_content)

if __name__ == "__main__":
    print(f"Servidor iniciado en http://localhost:{PORT}")
    print("La aplicación estará disponible en todas las interfaces de red")
    print("Para acceder desde otros dispositivos, usa la IP de tu computadora")
    app.run(host='0.0.0.0', port=PORT)