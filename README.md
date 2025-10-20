

# 📧 Email Automation Project with Python

This project is a Python script developed to automate the process of sending mass emails. It connects to the Gmail SMTP server to send messages and attachments, serving as a practical tool for communicating with multiple recipients automatically.

-----

### 🚀 Tecnologias Utilizadas

  * **Python:** Linguagem principal do projeto.
  * **`smtplib`:** Biblioteca padrão do Python para enviar e-mails usando o protocolo SMTP.
  * **`email.mime`:** Módulos para formatar e-mails, permitindo o envio de texto e anexos.
  * **`python-dotenv`:** Biblioteca para gerenciar variáveis de ambiente, garantindo a segurança das credenciais (como a senha de aplicativo).

-----

### 🧠 O que o Projeto Faz

O script é executado através de um **menu interativo** que guia o usuário. Ao escolher a opção de envio, o programa faz o seguinte:

1.  **Lê a Lista:** Carrega os e-mails dos destinatários a partir do arquivo `clientes.txt`.
2.  **Solicita Conteúdo:** Pede que o usuário insira dinamicamente o **Assunto** e o **Corpo da Mensagem** que será enviada.
3.  **Anexa:** Inclui um anexo padrão (`relatorio.pdf`).
4.  **Envia:** Conecta-se ao servidor e envia a mensagem personalizada (com assunto e corpo fornecidos) para cada destinatário.

As opções interativas do menu permitem ao usuário:

  * Enviar e-mails.
  * Adicionar, alterar ou remover destinatários.
  * Listar os destinatários existentes.

-----

### 💡 Aprendizados e Evolução

Este projeto foi um grande desafio e uma jornada de aprendizado. Inicialmente, o foco era apenas na automação básica, mas evoluiu com a inclusão de funcionalidades adicionais e, principalmente, com a **melhoria da robustez e tratamento de erros**.

As principais mudanças e aprendizados foram:

  * **Implementação de um Menu e Input:** A inclusão de um menu interativo e de inputs dinâmicos melhorou a usabilidade, permitindo que o usuário controle o fluxo do programa de forma intuitiva.
  * **Tratamento de Erros no Envio:** **Corrigimos um erro comum** (`servidor já estava desconectado`), refatorando o código para que a conexão com o servidor do Gmail seja estabelecida apenas uma vez, e cada e-mail seja enviado em um bloco de tratamento de erros individual. Isso garante que, mesmo que o envio para um destinatário falhe, o processo continue para os demais.
  * **Correção de Múltiplos Cabeçalhos `To`:** Outra melhoria crucial foi a resolução do erro `This message is not RFC 5322 compliant. There are multiple To headers`. Para cada e-mail, agora uma nova instância da mensagem é criada, assegurando que cada mensagem tenha um único e correto cabeçalho de destinatário.

-----

### 🎓 Contexto do Projeto

Este projeto foi desenvolvido como parte da imersão **"Imersão Python" da Escola Hashtag**, onde adquiri os conhecimentos fundamentais em automação, manipulação de arquivos e tratamento de erros. A busca por soluções para os desafios encontrados foi essencial para o amadurecimento do projeto.

-----

### ⚙️ Como Usar

Para configurar e rodar este projeto, siga os passos abaixo:

1.  **Clone o repositório:**

    ```bash
    git clone https://github.com/Daniela-guimaraes/automation-emails.git
    ```

2.  **Instale as dependências:**

    ```bash
    pip install python-dotenv
    ```

3.  **Configure suas credenciais e o e-mail do remetente:**

      * Crie um arquivo **`.env`** na raiz do projeto.
      * Insira suas credenciais, incluindo o **seu e-mail de remetente** e a **Senha de Aplicativo** gerada pelo Gmail (ou outra API Key):
        ```
        EMAIL_REMETENTE='seu-email-real@gmail.com'
        API_KEY='sua_senha_de_app'
        ```

4.  **Prepare a lista de destinatários:**

      * Edite o arquivo **`clientes.txt`** e insira os endereços de e-mail para os quais você deseja enviar os testes. **Para fins de privacidade e teste, use sua própria lista de e-mails ou e-mails de teste válidos.** É importante que cada endereço esteja em uma nova linha.

5.  **Execute o script:**

    ```bash
    python main.py
    ```

-----

### 🔮 Próximos Passos e Sugestões de Melhoria

Este projeto é um ótimo ponto de partida, mas há algumas áreas que podem ser aprimoradas para torná-lo ainda mais robusto e flexível:

* **Interface Gráfica (GUI):** Aprimorar a usabilidade do Menu de Linha de Comando (CLI) para uma Interface Gráfica, utilizando bibliotecas como Tkinter ou PyQt, tornando-o acessível a um público não técnico.
* **Anexo Dinâmico:** Implementar um input ou um seletor de arquivos para permitir que o usuário escolha dinamicamente qual anexo enviar.
* **Corpo em HTML:** Adicionar a funcionalidade de enviar e-mails formatados em HTML, permitindo mensagens mais ricas em vez de apenas texto simples.
* **Agendamento:** Incluir uma opção no menu para agendar o envio de e-mails para um horário futuro específico.

Sinta-se à vontade para explorar o código, fazer modificações e contribuir com melhorias\! Se tiver alguma dúvida, pode abrir uma **Issue** no repositório.
