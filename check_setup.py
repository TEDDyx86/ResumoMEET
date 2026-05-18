import os
import sys
import importlib

def check_package(package_name):
    try:
        importlib.import_module(package_name.replace('-', '_'))
        return True
    except ImportError:
        return False

def main():
    print("=== Verificação de Configuração: Sistema de Resumo de Reuniões ===\n")

    # 1. Verificar Arquivos
    files = ["main.py", "transcriber.py", "summarizer.py", "requirements.txt", ".env"]
    print("1. Verificando arquivos do projeto:")
    for f in files:
        status = "OK" if os.path.exists(f) else "FALTANDO"
        print(f"   - {f}: {status}")
    
    # 2. Verificar Dependências
    print("\n2. Verificando dependências instaladas:")
    dependencies = ["faster-whisper", "google-generativeai", "python-dotenv"]
    all_deps = True
    for dep in dependencies:
        status = "Instalado" if check_package(dep) else "NÃO ENCONTRADO"
        if status == "NÃO ENCONTRADO": all_deps = False
        print(f"   - {dep}: {status}")
    
    if not all_deps:
        print("\n   DICA: Execute 'pip install -r requirements.txt'")

    # 3. Verificar API Key
    print("\n3. Verificando Chave da API no .env:")
    if os.path.exists(".env"):
        with open(".env", "r") as f:
            content = f.read()
            if "GEMINI_API_KEY" in content and "SUA_CHAVE_AQUI" not in content:
                print("   - Chave configurada: SIM")
            else:
                print("   - Chave configurada: NÃO (Ainda contém o texto padrão ou está vazia)")
    else:
        print("   - Arquivo .env não encontrado.")

    print("\n" + "="*40)
    if all_deps and os.path.exists(".env"):
        print("Sua instância parece pronta! Tente rodar:\npython main.py seu_arquivo.mp4")
    else:
        print("Ajuste os itens acima antes de rodar o sistema.")

if __name__ == "__main__":
    main()
