from fastapi import FastAPI,  Request, HTTPException, WebSocket, WebSocketDisconnect
app = FastAPI()
connected_users = {}
@app.websocket("/ws/{user_id}")
async def websocket_endpoint(user_id:str,websocket:WebSocket):
    await websocket.accept()
    connected_users[user_id]=websocket
    print(connected_users)
    try:
        while True:
            data = await websocket.receive_text()
            print(data)
            for userid,values in connected_users.items():
                if userid!=user_id:await values.send_text(data)
            print("srittam")
    except:#for running this code use python -m uvicorn main:app
        try:#used nested exception handling just for making sure errors are not coming
            del connected_users[user_id]
            await websocket.close()
        except:pass