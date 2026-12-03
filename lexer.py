

def scanner(file):
    keywords = ["let","show","for","while","input","if","else","elif","then","end","do"]
    token = ""
    state = 1
    while True:
        pos = file.tell()
        ch = file.read(1)
        if ch == "":
            break
        if ch == ' ' or ch == '\n' or ch == '\t':
            
            continue
        if state == 1:
            if 'a' <= ch <= 'z' or 'A' <= ch <= 'Z':
                token = ch
                while True:
                    pos = file.tell()
                    ch = file.read(1)
                    if ('a' <= ch <= 'z' or 'A' <= ch <= 'Z'or '0' <= ch <= '9' or ch == '_'):
                        token += ch
                    else:
                        file.seek(pos)
                        break
                if token in keywords:
                    print(f"{token}: keyword")
                else:
                    print(f"{token}: identifier")
                token = ''
                state=1
                continue
            else:
                token = ''
                state = 2
                
        if state == 2:
            if '0' <= ch <= '9':
                token = ch
                state=3
                while True:
                    pos = file.tell()
                    ch = file.read(1)
                    if '0' <= ch <= '9':
                        token += ch
                        state=3
                    else:
                        file.seek(pos)
                        break
                print(f"{token}: number")
                token = ''
                state=1
                continue
            else:
                token=''
                state = 3
                
        if state == 3:
            if ch == '+' or ch == '=' or ch == '*' or ch == '/' or ch == '-' or ch == '%' or ch == '>' or ch == '<' or ch=='!':
                state=4
                token += ch
                pos = file.tell()
                ch = file.read(1)
                if (ch == '+' or  ch == '*' or ch == '-' or ch == '='):
                    state=5
                    if token == ch:
                        token += ch
                        state=6
                        print(f"{token}: operator")
                    elif ch == '=' and token in ('+', '-', '!', '<', '>', '*'):
                        state=7
                        token += ch
                        print(f"{token}: operator")
                    
                elif ch == '=' and (token == '<' or token == '>'):
                     state = 8
                     token += ch
                     print(f"{token}: operator")
                elif state==4:
                    if(token== '+' or token == '=' or token == '*' or token== '/' or token == '-' or token== '%' or token == '>' or token == '<'):
                        print(f"{token }: operator")
                if state==4:
                    
                    file.seek(pos)
                token = ''
                state = 1
                continue
            else:
                token = ''
                state = 10
                
        if state == 10:
            if (ch == '{' or ch=='(' or ch==':' or ch==';' or ch==','):
                token +=ch
                print(f"{token}: symbol")
                token = ''
                state=1
                continue

if __name__ == "__main__":
    with open("main.wepy", "r") as f:
        scanner(f)
    
            
                    
                    
            
            
