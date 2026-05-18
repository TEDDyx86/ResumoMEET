import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class Summarizer:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY não encontrada no arquivo .env")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')

    def summarize(self, transcription_text):
        """
        Envia a transcrição para o Gemini e retorna um resumo estruturado.
        """
        prompt = f"""
        Você é um assistente especialista em transcrição e resumo de reuniões, similar ao Otter.ai.
        Abaixo está a transcrição de uma reunião (com timestamps). 
        
        Sua tarefa é gerar um relatório estruturado em Markdown contendo:
        1. **Resumo Executivo**: Um parágrafo curto sobre o que foi a reunião.
        2. **Principais Focos/Tópicos**: Uma lista dos assuntos discutidos com uma breve descrição de cada um.
        3. **Decisões Tomadas**: Quais foram os martelos batidos.
        4. **Plano de Ação (Próximos Passos)**: Lista de tarefas e quem é o responsável (se mencionado).

        Transcrição:
        {transcription_text}

        Por favor, responda em Português do Brasil.
        """

        print("Solicitando resumo ao Gemini...")
        response = self.model.generate_content(prompt)
        return response.text

if __name__ == "__main__":
    # Teste rápido
    # summarizer = Summarizer()
    # print(summarizer.summarize("Transcrição de teste aqui..."))
    pass
