from fastapi_offline import FastAPIOffline
app = FastAPIOffline()


my_list = [10, 20, 30]
@app.get('/home/')
def home():
    return {'Welcome': 'FASTAPI'}

@app.get('/getItems/')
def get_all():
    return {'Items':my_list}

@app.post('/addItem/{new_item}')
def newitem(new_item: int):
    my_list.append(new_item)
    return {'My list after append': my_list}

@app.get('/LastItem/')
def get_lastitem():
    if len(my_list) > 0:
        return {'Last Item': my_list[-1]}
    
@app.delete('/removeItem/{del_item}')
def remove_item(del_item: int):
    if del_item in my_list:
        my_list.remove(del_item)
        return f"{del_item} Removed!"
    else:
        return f"{del_item} Not found!"



@app.put('/updateItem/{item_update}')
def update_item(old_item: int, new_item: int):
    if old_item in my_list:
        myindex = my_list.index(old_item)
        my_list[myindex] = new_item
        return {'New my list': my_list}
    else:
        return f"{old_item} Not found!"



















