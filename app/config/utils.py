from datetime import datetime

class Utils:
    
    @staticmethod
    def obter_ano_atual():
        return datetime.now().year
    
    @staticmethod
    def normalizar_cnpj(cnpj: str) -> str:
        #Remover tudo que não for número
        return cnpj.replace('/', '').replace('.', '').replace('-', '').strip()