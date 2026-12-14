from fastapi import FastAPI 

app = FastAPI(
    title="ConstruERP API",
    description="Sistema ERP para lojas de materiais de construção",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "sistema": "ConstruERP",
        "versao": "0.1.0",
        "mensagem": "Bem-vindo ao ConstruERP!" 
    }

@app.get("/health")
def health_check():
    return {
        "status": "online"
    }

