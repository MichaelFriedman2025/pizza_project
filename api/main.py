from fastapi import FastAPI,UploadFile,File
import uvicorn
from logic import DataProsesor as dp


app = FastAPI()

@app.post("/uploadfile")
async def upload_order(file :UploadFile = File(...)):
    data = await dp.recive_and_validate_json_file(file)
    dp.insert_data(data)
    dp.produce_data(data)
    return {"the file oreder rcives succesfuly."}
    
@app.get("/order/{order_id}")
def get_info_about_the_order(order_id:str):
    res = dp.checks_if_it_is_in_redis(order_id)
    if res:
        return {"source":"redis_cache","data":res}
    else:
        res = dp.get_data_from_mongo(order_id)
        dp.save_data_to_redis(res)
        return {"source":"mongodb","data":res}
    
if  __name__=="__main__":
    uvicorn.run("main:app",host="localhost",port=8000)
    


