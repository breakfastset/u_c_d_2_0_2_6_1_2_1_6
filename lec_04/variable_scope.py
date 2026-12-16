
def hello():
    global msg
    msg = "Hi how are you?"   # change the global var
    print(msg)

msg = "Hello World!"   # global var
hello()
print(msg)