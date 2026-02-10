import os
from compara_base_cerrada import comparar_listas as cl
from tkinter import filedialog, Tk
from pathlib import Path
from leer_archivos import lee_archivos as leer
from control_default import control_default as default
from genera_final import generar_reportes, generar_salida_errores, generar_muestra, generar_salida_errores_aumento

def obtener_rutas_completas():
    root = Tk()
    root.withdraw()
    root.attributes('-topmost', True)
    ruta_carpeta = filedialog.askdirectory(title="Seleccioná la carpeta")

    if ruta_carpeta:
        # Aquí generamos la ruta absoluta combinando carpeta + archivo
        rutas = [os.path.join(ruta_carpeta, f) for f in os.listdir(ruta_carpeta) 
                 if os.path.isfile(os.path.join(ruta_carpeta, f))]
        return rutas
    else:
        return []

if __name__ == "__main__":
    ruta_bases_cerradas=Path(__file__).resolve().parent.parent / "bases_cerradas.csv"
    
    lista_archivos=obtener_rutas_completas()
    
    ruta_carpeta=os.path.dirname(lista_archivos[0])
    
    mensajes=leer(lista_archivos)
    
    base_con_dft=default(mensajes[0])
    
    dic_controlado=cl(base_con_dft,ruta_bases_cerradas)
    
    casos_validados=generar_reportes(dic_controlado)
    
    generar_salida_errores(casos_validados[0])

    generar_salida_errores_aumento(mensajes[1])
    
    generar_muestra(casos_validados[1])
    
    print('Fin del proceso')