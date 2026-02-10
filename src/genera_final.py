from pathlib import Path

def generar_reportes(dic_a_validar):
    errores=[]
    casos_ok=[]
    fact_err=0
    fact_ok=0
    for indice, valor in dic_a_validar.items():
        
        if valor[0][11]=='m0_NOK' or valor[0][12]=='m1_NOK' or valor[0][13]=='m2_NOK' or valor[0][14]=='m3_NOK' or valor[0][15]=='m4_NOK' or valor[0][16]=='m5_NOK' or valor[0][17]=='m6_NOK':
            valor[0].append('Con errores')
            # print(valor)
            errores.append(valor)
            fact_err+=1
        else:
            valor[0][10]='OK'
            casos_ok.append(valor)
            fact_ok+=1
    print("Facturas en errores en las imagenes : " , fact_err)            
    print("Facturas OK: " , fact_ok)
    return errores, casos_ok    
    # valor[11] = 'Procesado'


def generar_salida_errores(validar_casos):
    salida_err=Path(__file__).resolve().parent /  "errores.csv"
    # print(len(validar_casos))
    with open(salida_err, 'w', encoding="UTF-8") as archivo:
         for item in validar_casos:
             archivo.write(f"{item}\n")


def generar_muestra(casos_ok):
    grupos={}
    a=0
    muestra=[]
    for fila in casos_ok:
        llave = (fila[0][3], fila[0][4], fila[0][5], fila[0][6], fila[0][7], fila[0][8], fila[0][9])
        
        if llave not in grupos:
            grupos[llave] = []
            a+=1 
            muestra.append(fila)
        grupos[llave].append(fila)
        
    salida_muestra=Path(__file__).resolve().parent /  "muestra.csv"
    with open(salida_muestra, 'w', encoding="UTF-8") as archivo:
         for item in muestra:
             archivo.write(f"{item}\n")


def generar_salida_errores_aumento(msg_aumento):
    salida_err=Path(__file__).resolve().parent /  "errores_aumento.csv"
    if len(msg_aumento)>0:
        with open(salida_err, 'w', encoding="UTF-8") as archivo:
            for item in msg_aumento:
                archivo.write(f"{item}\n")
        print("Facturas con errores del mensaje de aumentos: ", len(msg_aumento))
    else:
        print("No hay errores de aumento")
