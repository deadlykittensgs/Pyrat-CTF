import socket


#settign up the targer 

host = 'pyrat.thm' 

port =8000


#fuzzing word list 



wordlist = "/root/Tools/wordlists/dirbuster/directory-list-2.3-medium.txt"





# set up the request 



def fuzz_endpoint(wordlist):

    try:

        # open the wordlist 

        with open(wordlist, 'r') as file:

            for line in file: 

                # clean up all the new lines and strip to jsut text

                command = line.strip()



                # establish connection to the server 

                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:

                    s.connect((host, port))

                    # send the fuzz to the target host 

                    s.sendall(command.encode() + b'\n')



                    # receve responce

                    responce = s.recv(1024).decode().strip()

                

                # Logic catch valid rexponce 

                if responce != "" and "is not defined" not in responce and "leading zeros" not in responce:

                    print(f"responce", {responce})
                    print(f"command", {command})
    except FileNotFoundError:

        print(f"file not found")

    except Exception as e:

        print(f"an erropr occured {e}")



# run the function 



fuzz_endpoint(wordlist)



