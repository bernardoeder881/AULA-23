import pandas as pd 
import polars as pl
from datetime import datetime #bliblioteca q trabalha c/ tempo

ENDERECO_DADOS = r'../dados/'

try:
    print('Obtendo dados ...')
    inicio = datetime.now()

    lista_arquivos = ['202601_NovoBolsaFamilia.csv','202602_NovoBolsaFamilia.csv','202603_NovoBolsaFamilia.csv','202604_NovoBolsaFamilia.csv','202605_NovoBolsaFamilia.csv']
    
    df_bolsa_familia = None

    for arquivo in lista_arquivos: # o for vai passa em cada item do lista.
        print(f'Processando o arquivo: {arquivo}')
        df= pd.read_csv(ENDERECO_DADOS + arquivo, sep =';', encoding = 'iso-8859-1')
        #df= pl.read_csv(ENDERECO_DADOS + arquivo, separator =';', encoding = 'iso-8859-1')
        print(df.head())

        if df_bolsa_familia is None:
            df_bolsa_familia = df
        else:
            df_bolsa_familia = pd.concat([df_bolsa_familia,df])
        del df

        print(df_bolsa_familia.head)
        print(df_bolsa_familia.shape)
     

    final = datetime.now()
    print(f'Tempo de Execução: {final - inicio}') 
    #pandas 0:05:01.977640
    #polars 0:00:35.211766
except Exception as e:
    print(f'Erro ao realizar a leitura dos meses {e}')