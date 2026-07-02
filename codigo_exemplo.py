import logging
import os
import hmac


# Configuração básica de logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def sum_values(first_value, second_value):
    """
    Soma dois valores numéricos.
    """
    logging.info("Executando soma de valores.")
    return first_value + second_value


def calculate_positive_values_total(numbers):
    """
    Filtra números positivos, multiplica cada um por 2 e retorna o total.
    """
    logging.info("Processando lista de números.")

    doubled_positive_numbers = []

    for number in numbers:
        if number > 0:
            doubled_positive_numbers.append(number * 2)

    total_positive_values = sum(doubled_positive_numbers)

    logging.info("Processamento concluído com sucesso.")
    return total_positive_values


def divide_numbers(dividend, divisor):
    """
    Divide dois números com tratamento para divisão por zero.
    """
    try:
        logging.info("Executando divisão.")

        if divisor == 0:
            raise ZeroDivisionError("O divisor não pode ser zero.")

        return dividend / divisor

    except ZeroDivisionError as error:
        logging.error("Erro ao dividir números: %s", error)
        return None


def validate_credentials(username, password):
    """
    Valida credenciais de usuário sem expor senha hardcoded no código.
    A senha esperada deve ser configurada como variável de ambiente.
    """
    logging.info("Validando credenciais de usuário.")

    if not username or not password:
        logging.warning("Usuário ou senha não informado.")
        return False

    expected_username = os.getenv("APP_USERNAME")
    expected_password = os.getenv("APP_PASSWORD")

    if not expected_username or not expected_password:
        logging.error("Credenciais esperadas não configuradas no ambiente.")
        return False

    is_valid_username = hmac.compare_digest(username, expected_username)
    is_valid_password = hmac.compare_digest(password, expected_password)

    if is_valid_username and is_valid_password:
        logging.info("Login realizado com sucesso.")
        return True

    logging.warning("Falha na autenticação.")
    return False


# Execução
values = [1, 2, -1, 0]

processed_total = calculate_positive_values_total(values)
print(processed_total)

division_result = divide_numbers(10, 0)

if division_result is not None:
    print(division_result)
else:
    print("Não foi possível realizar a divisão.")