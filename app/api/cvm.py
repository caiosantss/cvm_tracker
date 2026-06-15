from app.config.utils import Utils
from app.core.fontes import FonteCVMBase
import requests
import zipfile
import io
import csv

class CVMClient:
    def __init__(self):
        self.ano = Utils.obter_ano_atual()
    
    def obter_dict_csv_fonte(self, fonte: FonteCVMBase) -> list[dict]:
        url = fonte.montar_url(self.ano)
        csv_interno = fonte.montar_csv_interno(self.ano)

        response = requests.get(f"{url}", timeout=30)
        response.raise_for_status()
        
        zip_em_bytes = io.BytesIO(response.content)
        
        with zipfile.ZipFile(zip_em_bytes) as arquivo_zip:
            with arquivo_zip.open(csv_interno) as csv_binario:
                #Binario -> Texto
                arquivo_csv_texto = io.TextIOWrapper(csv_binario, encoding="latin-1")
                
                leitor = csv.DictReader(arquivo_csv_texto, delimiter=';')
                
                linhas = list(leitor)
        
        return linhas
                 
                
    
    
    def obter_last_modified(self, fonte: FonteCVMBase) -> str | None:
        url = fonte.montar_url(self.ano)
        csv_interno = fonte.montar_csv_interno(self.ano)

        response = requests.head(f"{url}{csv_interno}", timeout=15)
        response.raise_for_status()
        
        return response.headers.get('Last-Modified')
        