import socket, sys

def is_open(port, host='127.0.0.1'):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.5)
        return s.connect_ex((host, port)) == 0

if __name__ == '__main__':
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    print(f'Port {p}:', 'IN USE' if is_open(p) else 'FREE')
