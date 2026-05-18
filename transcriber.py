import os
from faster_whisper import WhisperModel

class Transcriber:
    def __init__(self, model_size="base", device="cuda", compute_type="int8"):
        """
        Inicializa o modelo Whisper.
        Model sizes: 'tiny', 'base', 'small', 'medium', 'large-v3'
        """
        print(f"Carregando modelo Whisper ({model_size})...")
        self.model = WhisperModel(model_size, device=device, compute_type=compute_type)

    def transcribe(self, audio_path):
        """
        Transcreve o arquivo de áudio e retorna o texto completo.
        """
        if not os.path.exists(audio_path):
            raise FileNotFoundError(f"Arquivo não encontrado: {audio_path}")

        print(f"Transcrevendo: {audio_path}...")
        segments, info = self.model.transcribe(audio_path, beam_size=5)
        
        full_text = ""
        for segment in segments:
            full_text += f"[{segment.start:.2f}s -> {segment.end:.2f}s] {segment.text}\n"
            
        return full_text

if __name__ == "__main__":
    # Teste rápido se executado diretamente
    # transcriber = Transcriber()
    # print(transcriber.transcribe("seu_audio.mp3"))
    pass
