from app.config.utils import Utils


class FonteCVMBase:
    def __init__(self, nome, url_template, csv_interno_template,
                 col_cnpj, col_nome, col_categoria, col_link, col_id, col_data):
        
        self.nome = nome
        self.url_template = url_template
        self.csv_interno_template = csv_interno_template
        self.col_cnpj = col_cnpj
        self.col_nome = col_nome
        self.col_categoria = col_categoria
        self.col_link = col_link
        self.col_id = col_id
        self.col_data = col_data
    
    def montar_url(self, ano):
        return self.url_template.format(ano=ano)
    
    def montar_csv_interno(self, ano):
        return self.csv_interno_template.format(ano=ano)

    def extrair_id(self, linha):
        return linha[self.col_id]
    
    def criar_documento(self, linha) -> "Documento":
        return Documento(
            fonte_nome=self.nome,
            cnpj=Utils.normalizar_cnpj(linha[self.col_cnpj]),
            nome_empresa=linha[self.col_nome],
            categoria=linha[self.col_categoria],
            link=linha[self.col_link],
            id_documento=self.extrair_id(linha),
            data=linha[self.col_data]
        )


class FonteIPE(FonteCVMBase):
    def __init__(self):
        super().__init__(
            nome="IPE",
            url_template="https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/IPE/DADOS/ipe_cia_aberta_{ano}.zip",
            csv_interno_template="ipe_cia_aberta_{ano}.csv",
            col_cnpj="CNPJ_Companhia",
            col_nome="Nome_Companhia",
            col_categoria="Categoria",
            col_link="Link_Download",
            col_id="Protocolo_Entrega",
            col_data="Data_Entrega"
        )

    def extrair_id(self, linha):
        return f"{linha['Protocolo_Entrega']}_v{linha['Versao']}"

class FonteDFP(FonteCVMBase):
    def __init__(self):
        super().__init__(
            nome="DFP",
            url_template="https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/DFP/DADOS/dfp_cia_aberta_{ano}.zip",
            csv_interno_template="dfp_cia_aberta_{ano}.csv",
            col_cnpj="CNPJ_CIA",
            col_nome="DENOM_CIA",
            col_categoria="CATEG_DOC",
            col_link="LINK_DOC",
            col_id="ID_DOC",
            col_data="DT_RECEB"
        )

class FonteITR(FonteCVMBase):
    def __init__(self):
        super().__init__(
            nome="ITR",
            url_template="https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/ITR/DADOS/itr_cia_aberta_{ano}.zip",
            csv_interno_template="itr_cia_aberta_{ano}.csv",
            col_cnpj="CNPJ_CIA",
            col_nome="DENOM_CIA",
            col_categoria="CATEG_DOC",
            col_link="LINK_DOC",
            col_id="ID_DOC",
            col_data="DT_RECEB"
        )
        
class Documento:
    def __init__(self, fonte_nome, cnpj, nome_empresa, categoria, link, id_documento, data):
        self.fonte_nome = fonte_nome    
        self.cnpj = cnpj                  
        self.nome_empresa = nome_empresa
        self.categoria = categoria
        self.link = link
        self.id_documento = id_documento  
        self.data = data