from collections import defaultdict

def comparar_listas(facturas, bases_cerradas):

    # 1. Crear el diccionario usando el segundo campo (índice 1) como clave
    dict_indice = defaultdict(list)

    for sublista in facturas:
        clave = sublista[1]  # El ID largo: '1003553143710002'
        dict_indice[clave].append(sublista)

    base_c=[]
    with open(bases_cerradas, 'r',encoding="UTF-8") as archivo:
        for linea in archivo:
            dato=linea.strip().split(";")
            base_c.append(dato)
        archivo.close

        for caso in base_c:
            if caso[0] in dict_indice:           
                coincidencias = dict_indice[caso[0]]    

            # if caso[0]=='1001644514410002':
            #     print(coincidencias)

                if caso[1]!='':
                    if caso[1]==coincidencias[0][3]:
                        coincidencias[0][11]='m0_OK'
                    else:
                        coincidencias[0][11]='m0_NOK'
                if caso[2]!='':
                    if caso[2]==coincidencias[0][4]:
                        coincidencias[0][12]='m1_OK'
                    else:
                        coincidencias[0][12]='m1_NOK'
                if caso[3]!='':
                    if caso[3]==coincidencias[0][5]:
                        coincidencias[0][13]='m2_OK'
                    else:
                        coincidencias[0][13]='m2_NOK'
                if caso[4]!='':
                    if caso[4]==coincidencias[0][6]:
                        coincidencias[0][14]='m3_OK'
                    else:
                        coincidencias[0][14]='m3_NOK'
                if caso[5]!='':
                    if caso[5]==coincidencias[0][7]:
                        coincidencias[0][15]='m4_OK'
                    else:
                        coincidencias[0][15]='m4_NOK'
                if caso[6]!='':
                    if caso[6]==coincidencias[0][8]:
                        coincidencias[0][16]='m5_OK'
                    else:
                        coincidencias[0][16]='m5_NOK'
                if caso[7]!='':
                    if caso[7]==coincidencias[0][9]:
                        coincidencias[0][17]='m6_OK'
                    else:
                        coincidencias[0][17]='m6_NOK'

        return dict_indice            