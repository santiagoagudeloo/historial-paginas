def retroceder(historial, pasos):

    # caso base de error 404
    pagina_actual = historial[-1] # Verificar la pagina actual
    if "Error 404: Campus Virtual" in pagina_actual:
        print(f"Se encontró '{pagina_actual}'. Se detuvo retroceso por seguridad.")
        return historial
    
    # Caso recursivo: retrocede una página
    pagina_eliminada = historial.pop()
    print(f"Retrocediendo desde: {pagina_eliminada}")
    print(f"Historial: {historial}")
    print(f"Pasos: {pasos - 1}\n")
    
    # Llamada recursiva
    return retroceder(historial, pasos - 1)

mi_navegacion = [
    "google.com", 
    "uniminuto.edu", 
    "Error 404: Campus Virtual", 
    "github.com", 
    "stackoverflow.com"]

print("Navegador Web")
print(f"Historial: {mi_navegacion}")
print(f"Numero de páginas: {len(mi_navegacion)}\n")

# retrocediendo
respuesta = retroceder(mi_navegacion, 5)
print("Finalizado:", respuesta)