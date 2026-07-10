from sklearn.feature_extraction.text import CountVectorizer  
from stop_words import get_stop_words


def construirIndiceInvertido(documentos):#funcion para construir el indice 
    indiceInvertido = {}#diccionario donde se el indice
    conectores = get_stop_words('spanish')

#configuramos el vectorizador para tokenizar el texto
    vectorizador = CountVectorizer(
        token_pattern=r'(?u)\b\w\w\w+\b',
        stop_words= conectores
    )

    for nombreArchivo in documentos:#recorre cada documento de la colección
        with open(nombreArchivo, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()#leemos los archivos 
        matriz_frecuencias = vectorizador.fit_transform([contenido])#calcula la frecuencia de cada palabra
       #obtiene las palabras y la cantidad de veces 
        palabras = vectorizador.get_feature_names_out()
        conteos = matriz_frecuencias.toarray()[0]

        for palabra, conteo in zip(palabras, conteos):
            #si la palabra aún no existe en el indide se crea
            if palabra not in indiceInvertido:
                indiceInvertido[palabra]={}
            indiceInvertido[palabra][nombreArchivo] = int(conteo)
    
    indiceOrdenado = dict(sorted(indiceInvertido.items()))
    ##CREAMOS EL ARCHIVO DONDE SE GUARDARÁ EL REPORTE DE LOS RESULTADOS 
    with open("indice_invertido.txt", "w", encoding="utf-8") as archivo:
        for palabra, documentosPalabra in indiceOrdenado.items():
            archivo.write(f"{palabra}:\n")

            for documento, frecuencia in documentosPalabra.items():
                archivo.write(f"  {documento} -> {frecuencia}\n")
            archivo.write("\n")
    return indiceOrdenado

if __name__ == '__main__':
    documentos = ['d1.txt', 'd2.txt','d3.txt','d4.txt','d5.txt','d6.txt','d7.txt','d8.txt','d9.txt','d10.txt','d11.txt','d12.txt','d13.txt','d14.txt','d15.txt','d16.txt','d17.txt','d18.txt','d19.txt','d20.txt']
    indice = construirIndiceInvertido(documentos)

    frecuenciaTotal ={}#diccionario para el total de veces que aparece cada palabra
    for palabra, documentos in indice.items():
        frecuenciaTotal[palabra] = sum(documentos.values())#sumamos las veces que aparece en cada documento

    while True:
        #se solicita la palabra para bucar 
        palabraBuscar = input("introduce la palabrita que quieres buscar: ").lower().strip()
        if palabraBuscar in indice:
            print("resultado: ")
#se  obtienen los documentos y las frecuencias y se ordenan 
            documentosAsociados = indice[palabraBuscar]
            documentos_ordenados = sorted(documentosAsociados.items(), key=lambda item: item[1], reverse=True)
            #mostramos los primeros 15 resultados. 
            top_15_documentos = documentos_ordenados[:15]
            print(f"\n{len(top_15_documentos)} documentos donde más aparece '{palabraBuscar}':")            
    
            for posicion, (doc, veces) in enumerate(top_15_documentos, start=1):
                print(f"  {posicion}. Archivo: {doc} (Aparece {veces} veces)")

        
        else:
            print("no se encontró")
        
