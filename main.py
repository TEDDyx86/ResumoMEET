import argparse
import os
import sys
from transcriber import Transcriber
from summarizer import Summarizer

def main():
    parser = argparse.ArgumentParser(description="Sistema Local de Resumo de Reuniões (Otter-style)")
    parser.add_argument("input", help="Caminho para o arquivo de áudio ou vídeo (mp3, wav, m4a, mp4, etc.)")
    parser.add_argument("--model", default="base", help="Tamanho do modelo Whisper (tiny, base, small, medium, large-v3). Padrão: base")
    
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"Erro: Arquivo '{args.input}' não encontrado.")
        sys.exit(1)

    try:
        # 1. Transcrição
        transcriber = Transcriber(model_size=args.model)
        transcription = transcriber.transcribe(args.input)
        
        # 2. Sumarização
        summarizer = Summarizer()
        summary = summarizer.summarize(transcription)

        # 3. Salvar Resultado
        base_name = os.path.splitext(args.input)[0]
        output_file = f"{base_name}_resumo.md"
        
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(summary)
            f.write("\n\n---\n")
            f.write("### Transcrição Original\n")
            f.write(transcription)

        print("-" * 30)
        print(f"Sucesso! Resumo gerado em: {output_file}")
        print("-" * 30)
        print(summary)

    except Exception as e:
        print(f"Ocorreu um erro durante o processamento: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
