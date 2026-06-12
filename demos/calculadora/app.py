import web

urls = (
    '/', 'Index',
    '/calculadora', 'Calculadora'
)

app = web.application(urls, globals())
render = web.template.render('views')

class Index:
    def GET(self):
        return render.index()

class Calculadora:
    def GET(self):
        numero_1 = 0.0
        numero_2 = 0.0
        resultado = 0.0
        return render.calculadora(numero_1, numero_2, resultado)
    
    def POST(self):
        formulario = web.input()
        
        try:
            numero_1 = float(formulario.get('numero_1', 0))
            numero_2 = float(formulario.get('numero_2', 0))
            operacion = formulario.get('operacion', 'suma')
            
            if operacion == "Sumar":
                resultado = numero_1 + numero_2
            elif operacion == "Restar":
                resultado = numero_1 - numero_2
            elif operacion == "Multiplicacion":
                resultado = numero_1 * numero_2
            elif operacion == "Division":
                if numero_2 == 0:
                    resultado = "Error: División por cero"
                else:
                    resultado = numero_1 / numero_2
            elif operacion == "Raiz":
                resultado = numero_1 ** 0.5
            elif operacion == "Potencia":
                resultado = numero_1 * numero_1
            elif operacion == "Modulo":
                resultado = numero_1 % numero_2
            elif operacion == "Limpiar":
                resultado = 0.0 
                numero_1 = 0.0 
                numero_2 = 0.0
            else:
                resultado = "Operación no válida"
                
        except ValueError:
            resultado = "Error: Ingresa números válidos"
        
        return render.calculadora(numero_1, numero_2, resultado)

if __name__ == "__main__":
    app.run()