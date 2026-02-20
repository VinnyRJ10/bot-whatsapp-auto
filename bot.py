print("Bot iniciado com sucesso!")

while True:
    mensagem = input("Cliente: ").lower()

    if "horario" in mensagem:
        print("Bot: Nosso horário é de segunda a sexta, das 8h às 18h.")

    elif "endereco" in mensagem:
        print("Bot: Estamos localizados na Rua Exemplo, número 123.")

    elif "preco" in mensagem:
        print("Bot: Informe qual produto você deseja para enviarmos o preço.")

    elif "oi" in mensagem or "ola" in mensagem:
        print("Bot: Olá! Como posso ajudar você hoje?")

    else:
        print("Bot: Desculpe, não entendi. Pode repetir?")
