import json
from typing import Dict

import pika


class RabbitPublisher:
    def __init__(self) -> None:
        self.__host = "localhost"
        self.__port = 5672
        self.__username = "guest" # esconder com variável de ambiente
        self.__password = "guest"
        self.__exchange = "data_exchange"
        self.__channel = self.__create_channel()

    def __create_channel(self):
        connection_parameters = pika. ConnectionParameters(
            host=self.__host,
            port=self.__port,
            credentials=pika.PlainCredentials(
                username=self.__username,  # esconder com variável de ambiente
                password=self.__password
            )
        )

        channel = pika.BlockingConnection(connection_parameters).channel()
        return channel

    def send_message(self, body: Dict):
        self.__channel.basic_publish(
            exchange=self.__exchange,
            routing_key="RK",
            body=json.dumps(body), # mensagem
            properties=pika.BasicProperties(
                delivery_mode=2 # modo de entrega com persistencia de dados(melhor durabilidade)
            )
        )


rabbit_publisher = RabbitPublisher()
rabbit_publisher.send_message(
    {"message": "olá, mundo!"}
)
