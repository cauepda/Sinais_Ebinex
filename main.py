from datetime import datetime, timedelta
import os
import telebot
import time
from dotenv import load_dotenv

try:
    from loader import loader
except ModuleNotFoundError:
    raise ModuleNotFoundError(
        "Pacote 'loader' não encontrado. Ele é proprietário, precisa ser instalado ou copiado para o diretório atual."
    )


load_dotenv()
tempo_execucao = 30
incremento = float(os.getenv("INCREMENTO"))
min_prob_long_inicial = float(os.getenv("MIN_PROBABILITY_LONG"))
min_prob_short_inicial = float(os.getenv("MIN_PROBABILITY_SHORT"))

class BotTelegram():
    def __init__(self):
        self.token = os.getenv("TELEGRAM_BOT_TOKEN")
        self.chat_id = os.getenv("TELEGRAM_CHAT_ID")
        self.bot = telebot.TeleBot(self.token)
        
    def send_messagem(self, message):
        self.bot.send_message(self.chat_id, message, parse_mode='Markdown')

bot = BotTelegram()

def definir_parametros():
    data_available = os.listdir('data_pre_loaded')
    df_all_data, _ = loader(data_available, datetime.now().month, datetime.now().year, True, False).load_once()
    next_model = data_available[0].split('.')[0]
    pre_long_proba = float(df_all_data[f'prob_req_long'].iloc[-2])
    pre_short_proba = float(df_all_data[f'prob_req_short'].iloc[-2])
    return (pre_long_proba, pre_short_proba)

def main():
    pre_long_proba, pre_short_proba = definir_parametros()
    bot.send_messagem("Iniciando avisos no Telegram...")
    
    operacao_minutes = [14, 29, 44, 59]
    pre_operacao_minutes = [12, 27, 42, 57]

    while True:
        try:
            data_atual = datetime.now()  

            if data_atual.minute in pre_operacao_minutes and data_atual.second == tempo_execucao:
                data_available = os.listdir('data_pre_loaded')
                df_all_data, _ = loader(data_available, data_atual.month, data_atual.year, True, False).load_once()
                next_model = data_available[0].split('.')[0]
                pre_long_proba = float(df_all_data[f'prob_req_long'].iloc[-2])
                pre_short_proba = float(df_all_data[f'prob_req_short'].iloc[-2])
        
            if data_atual.minute in operacao_minutes and data_atual.second == tempo_execucao:
                try:
                    data_available = os.listdir('data_pre_loaded')
                    df_all_data, _ = loader(data_available, data_atual.month, data_atual.year, True, True).load_once()
                    next_model = data_available[0].split('.')[0]
                    last_prediction = float(df_all_data[f'prediction'].iloc[-1])
                    last_proba = float(df_all_data[f'Probas'].iloc[-1])
                    result_last_operation = float(df_all_data[f'profit'].iloc[-2])

                    if result_last_operation > 0:
                        prob_long = pre_long_proba - incremento * 0.9
                        prob_short = pre_short_proba - incremento * 0.9
                    elif result_last_operation < 0:
                        prob_long = pre_long_proba + incremento
                        prob_short = pre_short_proba + incremento
                    else:
                        prob_long = pre_long_proba
                        prob_short = pre_short_proba

                    prob_long = max(prob_long, min_prob_long_inicial)
                    prob_short = max(prob_short, min_prob_short_inicial)

                    
                    if last_proba >= prob_long and last_prediction == 0:
                        msg = f'Nova entrada LONG 🟢 detectada!\n'
                    elif last_proba >= prob_short and last_prediction == 1:
                        msg = f'Nova entrada SHORT 🔴 detectada!\n'
                    else:
                        msg = f'Nenhuma entrada detectada.\n'
                        msg += f'Probabilidade: {round(last_proba, 4)}\n'
                        msg += f'Predição: {'LONG' if last_prediction == 0 else 'Short'}\n'
                    
                    bot.send_messagem(msg)
                    time.sleep(60 - data_atual.second)
                    
                except Exception as e:
                    print(f"Ocorreu um erro: {e}")
                    try:
                        bot.send_messagem("Exceção durante envio de sinais!")
                    except Exception as telegram_error:
                        print(f"Falha no Telegram: {telegram_error}")
                    time.sleep(60)
            
            time.sleep(0.5)
        
        except Exception as e:
                    print(f"Ocorreu um erro: {e}")
                    try:
                        bot.send_messagem("Exceção durante envio de sinais!")
                    except Exception as telegram_error:
                        print(f"Falha no Telegram: {telegram_error}")
                    time.sleep(60)

if __name__ == "__main__":
    main()