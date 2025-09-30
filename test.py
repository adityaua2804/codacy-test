import os

password = "12345"   # hardcoded password (bad practice)

def connect():
    os.system("echo Connecting with password " + password)

connect()
