# Sinais_Ebinex

Script que recebe sinais de uma estratégia proprietária, aplica filtros de risco e envia alertas de entrada pelo Telegram.

---

## ⚙️ Requisitos
- Python 3.9+  
- Um bot criado no Telegram (@BotFather)

---

## 🚀 Passo a passo para rodar

1. **Clone o repositório**  
   ```bash
   git clone https://github.com/seu-usuario/Sinais_Ebinex.git
   cd Sinais_Ebinex
   ```

2. **Crie um ambiente virtual (opcional, mas recomendado)**
    ```bash
    python -m venv venv
    source venv/bin/activate  # Windows: venv\Scripts\activate
    ```

3. **Configure as variáveis de ambiente**
    * Copie o arquivo de exemplo:
    ```bash
    cp .env.example .env
    ```
    * Preencha no .env:
        * `TELEGRAM_BOT_TOKEN` – token gerado pelo @BotFather
        * `TELEGRAM_CHAT_ID` – ID numérico ou @canal onde os sinais serão enviados
        * Parâmetros de risco (`MIN_PROBABILITY_LONG`, etc.) caso queira ajustar

4. **Adicione a implementação da estratégia**
    * Coloque a classe add_models/ (não incluído no repositório público).

5. **Execute**
    ```bash
    python main.py
    ```

O bot iniciará e enviará “Iniciando avisos no Telegram…” no chat configurado.
A partir daí, novos sinais aparecerão de acordo com a cadência interna da estratégia.