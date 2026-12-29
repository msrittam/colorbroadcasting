from uuid import uuid4
from tkinter import *
import random
from time import sleep
import websockets
import asyncio
import socket 
import threading
import _thread
import tkinter as tk
import websocket
root=Tk()
root.resizable(width=False,height=False)
root.geometry("1140x240")
root.configure(background="darkgreen")
arrayvalues=["orangered","green","darkorange","skyblue",
"pink","orange","maroon","indigo","gray","brown","darkgreen"]
changedcolor="orangered"
wsobject = None
string=str(uuid4())#this string created for making unique connectionurl for making new user
connectionurl="ws://localhost:8000/ws/"
connectionurl=connectionurl+string
def connect():
    global wsobject#below code making connection with websocket and changing the global variable
    try:
        wsobject = websocket.WebSocketApp(connectionurl,on_message=receive)
        wsobject.run_forever()
    except:wsobject=None#incase websocket server has not started then exception should not come
def receive(wsobject, params):#upon recieving any color through broadcasting this function changes the color for self
    try:button=Button(root,relief="raised",bg=params).place(x=6,y=72,height=162,width=1128)
    except:pass
def changecolor(params):
    global wsobject
    try:#below code broadcasts the colour for every windows and simultaneously changes the colour for self also
        wsobject.send(params)
        button=Button(root,relief="raised",bg=params).place(x=6,y=72,height=162,width=1128)
    except:pass
def main():
    for keys,values in enumerate(arrayvalues):#this function gives the default white color box and also gives the options for changing the colors
        button=Button(root,relief="raised",bg=values,command=lambda params=values:changecolor(params)).place(x=6+66*keys,y=6,height=60,width=60)
    button=Button(root,relief="raised",bg="white").place(x=6,y=72,height=162,width=1128)
threading.Thread(target=connect, daemon=True).start()#this makes websocket connection happen from diffrent thread
main()
root.mainloop()
#references=blog.stackademic.com/websockets-in-python-e8f845d52640
#livekit video calling using docker and tkinter and fastapi
#how to send messages in websocket using tkinter
#how to send messages in websocket using tkinter and please make this simple like donot make any ui 
#and donot append words also and use only minimum class and function where sending and recieving