from servicio.cadena import ejecutar, ModeloSimulado

def test_una_pregunta_compuesta_recibe_las_dos_respuestas():
    texto, fuentes = ejecutar("Cuanto tarda el envio y puedo devolver?")
    print(f"texto: {texto}", f"fuentes: {fuentes}")
    assert "30 dias" in texto
    assert "5 dias habiles" in texto

def test_con_la_instruccion_de_todo_el_contexto_junta_las_lineas():
    prompt = (
        "Usa todo el contexto.\n"
        "Contexto:\n- Tienes 30 dias.\n- Envios en 5 dias.\n"
        "Pregunta: Plazo?"
    )
    assert ModeloSimulado().generar(prompt) == (
        "Tienes 30 dias. Envios en 5 dias."
    )