import socket

BROKER_HOST = 'localhost'
BROKER_PORT = 1883
TOPIC = 'broker/temperatura'

def main():
    with socket.create_connection((BROKER_HOST, BROKER_PORT)) as sock:
        subscribe_msg = f'SUBSCRIBE:{TOPIC}'
        sock.sendall(subscribe_msg.encode())
        print(f'Inscrito no tópico: {TOPIC}')
        while True:
            data = sock.recv(1024)
            if not data:
                break
            print('Recebido:', data.decode().strip())

if __name__ == '__main__':
    main()