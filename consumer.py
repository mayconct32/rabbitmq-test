import pika


class RabbitConsumer:
    def __init__(self, callback) -> None:
        self.__host = "localhost"
        self.__port = 5672
        self.__username = "guest"
        self.__password = "guest"
        self.__queue = "data_queue3"
        self.__callback = callback
        self.__channel = self.__create_channel()
        
    def __create_channel(self):
        connection_parameters = pika.ConnectionParameters(
            host=self.__host,
            port=self.__port,
            credentials=pika.PlainCredentials(
                username=self.__username,
                password=self.__password
            )
        )

        channel = pika.BlockingConnection(
            connection_parameters
        ).channel()

        channel.queue_declare(
            queue=self.__queue,
            durable=True,
            arguments={
                "x-overflow": "reject-publish"
            } # declarando o atributo pertencente a fila "data_queue3" 
        ) 
        
        # "x-overflow": "reject-publish" é o atributo que 
        # rejeita publicacoes enquanto a fila estiver cheia

        channel.basic_consume(
            queue=self.__queue,
            auto_ack=True,
            on_message_callback=self.__callback
        )

        return channel

    def start(self):
        print(f"Listen RabbitMQ on port 5672")
        self.__channel.start_consuming()


def callback_function(ch, method, properties, body):
    print(body)


rabbitmq_consumer = RabbitConsumer(callback_function)
rabbitmq_consumer.start()