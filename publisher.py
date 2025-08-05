import socket
import time
import random 



BROKER_HOST = 'localhost'
BROKER_PORT = 1883
TOPIC = 'broker/temperatura'


def main():
    with socket.create_connection((BROKER_HOST, BROKER_PORT)) as sock:
        while True:
            temperatura = random.randint(-10, 42)
            MESSAGE = "Temperatura atual: {}.".format(temperatura)
            msg = f'PUBLISH:{TOPIC}:{MESSAGE}'
            sock.sendall(msg.encode())
            print(f'Publicado: {msg}')
            time.sleep(10)  # publica a cada 10 segundos

if __name__ == '__main__':
    main()