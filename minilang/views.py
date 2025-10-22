from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from antlr4 import InputStream, CommonTokenStream
from MiniLangLexer import MiniLangLexer
from MiniLangParser import MiniLangParser
from MiniLangVisitorImpl import MiniLangVisitorImpl
import sys
import io


def index(request):
    # Página simple que muestra el formulario para cálculo rápido (x,y)
    x = 0
    y = 0
    resultado = None
    z = None
    x_final = None
    x0 = None
    y0 = None

    if request.method == 'POST' and 'x' in request.POST:
        try:
            x_input = int(request.POST.get('x', 0))
            y_input = int(request.POST.get('y', 0))

            x0 = x_input
            y0 = y_input

            z = x0 * y0 + 10
            x_final = x0 + 1

            x = x0
            y = y0
            resultado = True
        except ValueError:
            resultado = None

    return render(request, 'minilang/index.html', {
        'x': x,
        'y': y,
        'resultado': resultado,
        'z': z,
        'x_final': x_final,
        'x0': x0,
        'y0': y0,
    })


@csrf_exempt
def run_code(request):
    """Recibe código MiniLang en POST (campo 'code') y devuelve la salida del intérprete."""
    output_text = ''
    code = ''
    if request.method == 'POST':
        code = request.POST.get('code', '')
        try:
            # Preparar lexer/parser
            input_stream = InputStream(code)
            lexer = MiniLangLexer(input_stream)
            stream = CommonTokenStream(lexer)
            parser = MiniLangParser(stream)
            tree = parser.program()

            # Capturar stdout del visitor
            old_stdout = sys.stdout
            sys.stdout = io.StringIO()
            visitor = MiniLangVisitorImpl()
            visitor.visit(tree)
            output_text = sys.stdout.getvalue()
            sys.stdout = old_stdout
        except Exception as e:
            output_text = f'Error al ejecutar: {e}'

    return render(request, 'minilang/run.html', {'output': output_text, 'code': code})
