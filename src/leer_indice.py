import os


def lee_archivos_indice(lista_archivos,indice):
    mensajes=[]
    cuenta=''
    registro=''
    primera=True

    ruta=os.path.dirname(lista_archivos[0])
    for archivo in lista_archivos:
        with open(archivo, 'r',encoding="latin-1") as archivo:
            for linea in archivo:
                dato=linea.split("|")
                if dato[0]=='10051':
                    cuenta=dato[1]
                if dato[0]==indice:
                    registro=linea
                if dato[0]=='00000':
                    if primera:
                        primera=False
                    else:
                        mensajes.append([cuenta,registro])
                        print(cuenta,registro)
                    cuenta=''
                    registro=''
    return mensajes