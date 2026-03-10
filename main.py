import os,shlex


current_path=os.curdir

def print_signature()-> str|None:
    try:
        user_input =input(f"light-shell({current_path})=> ").strip() 
        if user_input == "exit":
            return None
        if not user_input:
            return None
        return user_input 

    except EOFError :
        return None 
    except KeyboardInterrupt :
        return None


def change_directory(path:str) -> None:
    global current_path
    try:
        os.chdir(path)
        current_path = path
        print(f"the path has been changed to {path}")
    except FileNotFoundError :
        print("Error directory does not exist")

def command_tokinizer(command:str) :
    # i want to use shlex in the first time to see how it will handle it, then i can try to make it myself
    command, *rest = shlex.split(command)
    return[command,rest] 

def print_command(command_array) -> None:
    for token in command_array:
        print(token)
def main():

    while(True):
        current_input = print_signature()
        if not current_input:
            break
        command, args = command_tokinizer(current_input)
        if  command == "cd":
            if len(args)>1 or len(args)==0:
                print("too many arguments for cd, try with less arguments")
                continue
            change_directory(args[0])
            continue

        myresult = os.fork()

        if myresult == 0:
            try:
                os.execvp(command,args)
            except Exception as error:
                print(f"error while executing the command {command} with error {error}")

        elif myresult > 0 :
            os.waitpid(myresult,0)
        else:
            print("child process has been failed")
            continue

if __name__ == "__main__":
    main()
