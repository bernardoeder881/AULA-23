#python -m venv venv
#pip install pandas
#Polars é um biblioteca que trabalha com multithread. Por isso , recomenda-se p trabalhos em larga escala.
#A Tendência é que seja mais rápido que o pandas pois o processamento de dados é feito em paralelo.
#http:polars.rs
import pandas as pd 
import polars as pl
from datetime import datetime #bliblioteca q trabalha c/ tempo
#https://portaldatransparencia.gov.br/download-de-dados/novo-bolsa-familia

# Lendo Bolsa Família
try:
    

    hora_incial = datetime.now()
    print('Carregando...')
    
    #df_janeiro = pd.read_csv(ENDERECO_DADOS +  '202601_NovoBolsaFamilia.csv', sep= ';', encoding='iso-8859-1')
    df_janeiro = pl.read_csv(ENDERECO_DADOS +  '202601_NovoBolsaFamilia.csv', separator= ';', encoding='iso-8859-1')
    
    print(df_janeiro.head)
    print(df_janeiro.shape) #O shape é para saber a quantidade de linhas e colunas
    print(df_janeiro.columns)# Colunas -  quantidade de colunas 
    hora_final = datetime.now()
    print(f'Tempo de Execução: {hora_final - hora_incial}') 
    #pandas 0:00:19.008213
    #polars 0:00:05.753529

except Exception as e:  
    print(f'Erro ao processar as informações: {e}')