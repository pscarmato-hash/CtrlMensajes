import os

def lee_archivos(lista_archivos):
    factura=''
    cuenta=''
    mensajes=[]
    mensajes_aumento=[]
    tiene_msj=False
    primera=True
    cobre_b2b=False
    smb_3x=False
    smb_2x=False
    movil=False
    segmento=''
    msg_aumento=False
    msg0=''
    msg1=''
    msg2=''
    msg3=''
    msg4=''
    msg5=''
    msg6=''
    ruta=os.path.dirname(lista_archivos[0])
    for archivo in lista_archivos:
        with open(archivo, 'r',encoding="latin-1") as archivo:
            for linea in archivo:
                dato=linea.split("|")
                if dato[0]=='10001':
                    factura=dato[4]
                if dato[0]=='10051':
                    cuenta=dato[1]
                if dato[0]=='10039':
                    msg0=dato[1][0:8]
                    msg1=dato[1][8:16]
                    msg2=dato[1][16:24]
                    msg3=dato[1][24:32]
                    msg4=dato[1][32:40]
                    msg5=dato[1][40:48]
                    msg6=dato[1][48:56]
                    tiene_msj=True
                if dato[0]=='10042' and dato[1]=='COBRE' and dato[2]=='B2B':
                    cobre_b2b=True
                if dato[0]=='10901' and dato[2][0:4]=='CUIT':
                    if dato[2][5:6]=='0' or dato[2][5:6]=='2':
                        smb_2x=True
                    if dato[2][5:6]=='3':
                        smb_3x=True
                if dato[0]=='12100' and dato[4]!='0':
                    movil=True
                if dato[0]=='29002':
                    msg_aumento=True
                if dato[0]=='00000':
                    if primera:
                        primera=False
                    else:
                        if not msg_aumento:
                            mensajes_aumento.append([factura,cuenta,'No tiene mensaje de aumento'])
                        if cobre_b2b:
                            segmento='COBRE-B2B'
                        elif smb_3x:
                            segmento='SMB-3X'
                        elif smb_2x:
                            segmento='SMB-2X'
                        else:
                            segmento='B2C'
                        mensajes.append([factura,cuenta,segmento,msg0,msg1,msg2,msg3,msg4,msg5,msg6,movil])
                    tiene_msj=False
                    cobre_b2b=False
                    smb_3x=False
                    smb_2x=False
                    msg_aumento=False
                    movil=False
                    factura=''
                    cuenta=''
                    segmento=''
                    msg0=''
                    msg1=''
                    msg2=''
                    msg3=''
                    msg4=''
                    msg5=''
                    msg6=''

    return mensajes, mensajes_aumento