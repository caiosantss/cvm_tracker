import requests
from zipfile import ZipFile
from pathlib import Path
import io
from app.core.fontes import FonteIPE
from app.api.cvm import CVMClient

class Run:
    def __init__(self):
        self.IPE = FonteIPE()
        self.cvm_client = CVMClient()
        
    #Teste
    def executar(self):
        linhas = self.cvm_client.obter_dict_csv_fonte(fonte=self.IPE)
        print(len(linhas))      
        print(linhas[0])    

def main():
    run = Run()
    run.executar()
    
if __name__ == "__main__":
    main()