def control_default(base):
    b2c_dft=[]
    smb_2x_dft=[]
    smb_3x_dft=[]
    cobre_b2b_dft=[]
    movil_dft=[]
    with open("parametros.csv", 'r', encoding="UTF-8") as archivo:
        for linea in archivo:
            dato=linea.split("=")
            if dato[0][0:3]=='B2C':
                b2c_dft.append(dato[1].strip())
            if dato[0][0:6]=='SMB-2X':
                smb_2x_dft.append(dato[1].strip())
            if dato[0][0:6]=='SMB-3X':
                smb_3x_dft.append(dato[1].strip())
            if dato[0][0:9]=='COBRE-B2B':
                cobre_b2b_dft.append(dato[1].strip())
            if dato[0][0:5]=='Movil':
                movil_dft.append(dato[1].strip())
    archivo.close
    # print(b2c_dft)
    # print(smb_2x_dft)
    # print(smb_3x_dft)
    # print(cobre_b2b_dft)
    resultado=[]
    primero=True
    for registro in base:
        if registro[2]=='B2C':
            if registro[3] == b2c_dft[0]:
                registro.append('m0_OK')
            else:
                registro.append('m0_NOK')
            if registro[4] == b2c_dft[1]:
                registro.append('m1_OK')
            else:
                registro.append('m1_NOK')
            if registro[5] == b2c_dft[2]:
                registro.append('m2_OK')
            else:
                registro.append('m2_NOK')
            if registro[6] == b2c_dft[3]:
                registro.append('m3_OK')
            else:
                registro.append('m3_NOK')
            if registro[7] == b2c_dft[4]:
                registro.append('m4_OK')
            else:
                registro.append('m4_NOK')
            if registro[8] == b2c_dft[5]:
                registro.append('m5_OK')
            else:
                registro.append('m5_NOK')
            if registro[9] == b2c_dft[6]:
                registro.append('m6_OK')
            else:
                registro.append('m6_NOK')
        if registro[2]=='SMB-2X':
            if registro[3] == smb_2x_dft[0]:
                registro.append('m0_OK')
            else:
                registro.append('m0_NOK')
            if registro[4] == smb_2x_dft[1]:
                registro.append('m1_OK')
            else:
                registro.append('m1_NOK')
            if registro[5] == smb_2x_dft[2]:
                registro.append('m2_OK')
            else:
                registro.append('m2_NOK')
            if registro[6] == smb_2x_dft[3]:
                registro.append('m3_OK')
            else:
                registro.append('m3_NOK')
            if registro[7] == smb_2x_dft[4]:
                registro.append('m4_OK')
            else:
                registro.append('m4_NOK')
            if registro[8] == smb_2x_dft[5]:
                registro.append('m5_OK')
            else:
                registro.append('m5_NOK')
            if registro[9] == smb_2x_dft[6]:
                registro.append('m6_OK')
            else:
                registro.append('m6_NOK')
        if registro[2]=='SMB-3X':
            if registro[3] == smb_3x_dft[0]:
                registro.append('m0_OK')
            else:
                registro.append('m0_NOK')
            if registro[4] == smb_3x_dft[1]:
                registro.append('m1_OK')
            else:
                registro.append('m1_NOK')
            if registro[5] == smb_3x_dft[2]:
                registro.append('m2_OK')
            else:
                registro.append('m2_NOK')
            if registro[6] == smb_3x_dft[3]:
                registro.append('m3_OK')
            else:
                registro.append('m3_NOK')
            if registro[7] == smb_3x_dft[4]:
                registro.append('m4_OK')
            else:
                registro.append('m4_NOK')
            if registro[8] == smb_3x_dft[5]:
                registro.append('m5_OK')
            else:
                registro.append('m5_NOK')
            if registro[9] == smb_3x_dft[6]:
                registro.append('m6_OK')
            else:
                registro.append('m6_NOK')

        if registro[2]=='COBRE-B2B':
            if registro[3] == cobre_b2b_dft[0]:
                registro.append('m0_OK')
            else:
                registro.append('m0_NOK')
            if registro[4] == cobre_b2b_dft[1]:
                registro.append('m1_OK')
            else:
                registro.append('m1_NOK')
            if registro[5] == cobre_b2b_dft[2]:
                registro.append('m2_OK')
            else:
                registro.append('m2_NOK')
            if registro[6] == cobre_b2b_dft[3]:
                registro.append('m3_OK')
            else:
                registro.append('m3_NOK')
            if registro[7] == cobre_b2b_dft[4]:
                registro.append('m4_OK')
            else:
                registro.append('m4_NOK')
            if registro[8] == cobre_b2b_dft[5]:
                registro.append('m5_OK')
            else:
                registro.append('m5_NOK')
            if registro[9] == cobre_b2b_dft[6]:
                registro.append('m6_OK')
            else:
                registro.append('m6_NOK')

        if registro[10]:
            if movil_dft[0]!='00000000':
                if registro[3]==movil_dft[0]:
                    registro[11]='m0_OK'                   
                else:
                    registro[11]='m0_NOK'
            if movil_dft[1]!='00000000':
                if registro[4]==movil_dft[1]:
                    registro[12]='m1_OK'                   
                else:
                    registro[12]='m1_NOK'
            if movil_dft[2]!='00000000':        
                if registro[5]==movil_dft[2]:
                    registro[13]='m2_OK'                   
                else:
                    registro[13]='m2_NOK'
            if movil_dft[3]!='00000000':
                if registro[6]==movil_dft[3]:
                    registro[14]='m3_OK'                   
                else:
                    registro[14]='m3_NOK'
            if movil_dft[4]!='00000000':
                if registro[7]==movil_dft[4]:
                    registro[15]='m4_OK'                   
                else:
                    registro[15]='m4_NOK'
            if movil_dft[5]!='00000000':
                if registro[8]==movil_dft[5]:
                    registro[16]='m5_OK'                   
                else:
                    registro[16]='m5_NOK'
            if movil_dft[6]!='00000000':
                if registro[9]==movil_dft[6]:
                    registro[17]='m6_OK'                   
                else:
                    registro[17]='m6_NOK'



            if primero:
                # print(registro)
                primero=False
        resultado.append(registro)
    return resultado