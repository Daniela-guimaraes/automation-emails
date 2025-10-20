import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os
import dotenv

dotenv.load_dotenv()
api_key = os.getenv("API_KEY")

def enviar_email():
    remetente = os.getenv("EMAIL_REMETENTE_PLACEHOLDER")
    senha = api_key
    
    with open("clientes.txt", "r") as arquivo:
        destinatarios_bcc = [linha.strip() for linha in arquivo.readlines() if linha.strip()]
    
    assunto = input("Digite o assunto do email: ")
    while not assunto:
        assunto = input("O assunto não pode estar vazio. Digite o assunto do email: ").strip()
    
    corpo = input("Digite o corpo do email: ")
    while not corpo:
        corpo = input("O corpo do email não pode estar vazio. Digite o corpo do email: ").strip()
    corpo += "\n\nEste é um email automático enviado pelo sistema de envio de emails."
    
    anexo = "relatorio.pdf"
    
    try:
        # Conecta ao servidor SMTP apenas uma vez
        servidor = smtplib.SMTP('smtp.gmail.com', 587, timeout=30)
        servidor.starttls()
        servidor.login(remetente, senha)

        # Prepara a mensagem base, que será clonada para cada destinatário
        base_mensagem = MIMEMultipart()
        base_mensagem['From'] = remetente
        base_mensagem['Subject'] = assunto

        # Adiciona o corpo do email
        base_mensagem.attach(MIMEText(corpo, 'plain'))

        # Adiciona o anexo
        if os.path.isfile(anexo):
            with open(anexo, 'rb') as arquivo:
                parte_anexo = MIMEBase('application', 'octet-stream')
                parte_anexo.set_payload(arquivo.read())
                encoders.encode_base64(parte_anexo)
                parte_anexo.add_header('Content-Disposition', f'attachment; filename={os.path.basename(anexo)}')
                base_mensagem.attach(parte_anexo)
        else:
            print(f"Arquivo {anexo} não encontrado.")

        # Loop para enviar para cada destinatário
        for destinatario in destinatarios_bcc:
            try:
                # Cria uma nova mensagem a partir da base para cada destinatário
                nova_mensagem = MIMEMultipart()
                nova_mensagem['From'] = remetente
                nova_mensagem['Subject'] = assunto
                nova_mensagem.attach(MIMEText(corpo, 'plain'))
                
                # Re-adiciona o anexo à nova mensagem (se existir)
                if os.path.isfile(anexo):
                    with open(anexo, 'rb') as arquivo:
                        parte_anexo_nova = MIMEBase('application', 'octet-stream')
                        parte_anexo_nova.set_payload(arquivo.read())
                        encoders.encode_base64(parte_anexo_nova)
                        parte_anexo_nova.add_header('Content-Disposition', f'attachment; filename={os.path.basename(anexo)}')
                        nova_mensagem.attach(parte_anexo_nova)
                
                # Adiciona o destinatário individualmente no cabeçalho To
                nova_mensagem['To'] = destinatario.strip()

                # Envia a nova mensagem
                servidor.sendmail(remetente, [destinatario.strip()], nova_mensagem.as_string())
                print(f"Email enviado com sucesso para: {destinatario}")
            except Exception as e:
                print(f"Erro ao enviar email para {destinatario}: {e}")
                continue

    except Exception as e:
        print(f"Erro na conexão com o servidor ou no login: {e}")
    finally:
        try:
            servidor.quit()
        except UnboundLocalError:
            print("A conexão com o servidor não foi estabelecida.")
        except Exception as e:
            print(f"Erro ao encerrar a conexão: {e}")

# Funções de Gerenciamento de Destinatários e Menu

def adicionar_destinatario():
    with open("clientes.txt", "a") as arquivo:
        novo_destinatario = input("Digite o email do destinatário a ser adicionado: ").strip()
        while not novo_destinatario:
            novo_destinatario = input("O email não pode estar vazio. Digite o email do destinatário a ser adicionado: ").strip()
        arquivo.write(novo_destinatario + "\n")
        print(f"Destinatário {novo_destinatario} adicionado com sucesso!")

def alterar_destinatario():
    with open("clientes.txt", "r") as arquivo:
        destinatarios = [linha.strip() for linha in arquivo.readlines() if linha.strip()]
    
    print("Destinatários atuais:")
    for i, destinatario in enumerate(destinatarios):
        print(f"{i + 1}. {destinatario}")
    
    try:
        indice = int(input("Digite o número do destinatário a ser alterado: ")) - 1
        if 0 <= indice < len(destinatarios):
            novo_destinatario = input("Digite o novo email do destinatário: ").strip()
            while not novo_destinatario:
                novo_destinatario = input("O email não pode estar vazio. Digite o novo email do destinatário: ").strip()
            destinatarios[indice] = novo_destinatario
            with open("clientes.txt", "w") as arquivo:
                arquivo.write("\n".join(destinatarios))
            print(f"Destinatário alterado para {novo_destinatario} com sucesso!")
        else:
            print("Índice inválido.")
    except ValueError:
        print("Entrada inválida. Por favor, insira um número.")

def remover_destinatario():
    with open("clientes.txt", "r") as arquivo:
        destinatarios = [linha.strip() for linha in arquivo.readlines() if linha.strip()]
    
    print("Destinatários atuais:")
    for i, destinatario in enumerate(destinatarios):
        print(f"{i + 1}. {destinatario}")
    
    try:
        indice = int(input("Digite o número do destinatário a ser removido: ")) - 1
        if 0 <= indice < len(destinatarios):
            destinatarios.pop(indice)
            with open("clientes.txt", "w") as arquivo:
                arquivo.write("\n".join(destinatarios))
            print("Destinatário removido com sucesso!")
        else:
            print("Índice inválido.")
    except ValueError:
        print("Entrada inválida. Por favor, insira um número.")

def listar_destinatarios():
    with open("clientes.txt", "r") as arquivo:
        destinatarios = [linha.strip() for linha in arquivo.readlines() if linha.strip()]
    
    print("Destinatários atuais:")
    for destinatario in destinatarios:
        print(destinatario)

def Menu():
    print("Menu de Opções:")
    print("1. Enviar email")
    print("2. Adicionar destinatário")
    print("3. Alterar destinatário")
    print("4. Remover destinatário")
    print("5. Listar destinatários")
    print("6. Sair")

    while True:
        try:
            opcao = int(input("Escolha uma opção: "))
            if opcao == 1:
                enviar_email()
            elif opcao == 2:
                adicionar_destinatario()
            elif opcao == 3:
                alterar_destinatario()
            elif opcao == 4:
                remover_destinatario()
            elif opcao == 5:
                listar_destinatarios()
            elif opcao == 6:
                print("Saindo...")
                break
            else:
                print("Opção inválida. Tente novamente.")
        except ValueError:
            print("Entrada inválida. Por favor, insira um número.")
            
# Chamada da função principal
Menu()