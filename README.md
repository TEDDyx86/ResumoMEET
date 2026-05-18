# Resumo de Reuniões Local (Estilo Otter.ai)

Este sistema transcreve arquivos de áudio ou vídeo (incluindo `.mp4`) localmente usando o `faster-whisper` e gera resumos inteligentes usando a API do Google Gemini.

## Pré-requisitos
- Python 3.8 ou superior.
- Uma chave de API do Google Gemini (obtenha em [aistudio.google.com](https://aistudio.google.com/)).

## Como Instalar

1. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure sua Chave de API:**
   Crie um arquivo chamado `.env` na raiz do projeto e adicione sua chave:
   ```env
   GEMINI_API_KEY=SUA_CHAVE_AQUI
   ```

3. **Verifique a configuração:**
   Roda o script de diagnóstico para garantir que tudo está pronto:
   ```bash
   python check_setup.py
   ```

## Como Usar

Execute o comando passando o caminho do arquivo de áudio ou vídeo:

```bash
python main.py caminho/para/sua_reuniao.mp4
```

### Opções:
- `--model`: Escolha o tamanho do modelo Whisper (`tiny`, `base`, `small`, `medium`, `large-v3`). O padrão é `base`. 
  - Ex: `python main.py audio.mp3 --model small`

## Otimização: Usando GPU (NVIDIA CUDA)

Por padrão, o sistema usa a **CPU** para ser compatível com qualquer computador. Se você possui uma placa de vídeo NVIDIA, pode tornar a transcrição muito mais rápida:

1. Abra o arquivo `transcriber.py`.
2. Altere a linha do `__init__`:
   ```python
   # De:
   def __init__(self, model_size="base", device="cpu", compute_type="int8"):
   # Para:
   def __init__(self, model_size="base", device="cuda", compute_type="float16"):
   ```
3. Certifique-se de ter os drivers CUDA instalados em sua máquina.

## O que o sistema entrega
- Um resumo executivo da reunião.
- Identificação dos focos principais.
- Lista de decisões tomadas.
- Plano de ação com próximos passos.
- Um arquivo `.md` salvo automaticamente com o resumo e a transcrição original.
