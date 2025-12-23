from fastapi import FastAPI, HTTPException
import psycopg2
import pandas as pd


# create FastAPI object
app = FastAPI()


# menghubungkan api dengan database
def getConnection():
    # create connection ke databse
    conn = psycopg2.connect(
        dbname="neondb", user="neondb_owner", password="npg_sLfVg8iW4EwO",
        host="ep-steep-water-a102fmjl-pooler.ap-southeast-1.aws.neon.tech",
    )

    return conn

# membuat endpoint
@app.get('/')
# function handler
async def getWelcome():
    return {
        "msg": "sample-fastapi-pg"
    }


# endpoint untuk mengambil data profile
@app.get('/profiles')
async def getProfiles():
    # connect ke database
    conn = getConnection()

    # ambil data dari database menggunakan pandas
    df = pd.read_sql("select * from profiles", conn) # bisa di custome sesuai kebutuhan kita mau pakai order by group by atau hanya beberapa column

    # kasih response
    return df.to_dict(orient="records")

# endpoint untuk ambil data profile dengan filter
@app.get('profiles/{id}')
async def getProfileById(id: int):
    # connect ke database
    conn = getConnection()

    # ambil data dari database menggunakan pandas
    df = pd.read_sql(f"select * from profiles where id = {id}", conn) 

    # cek jika datanya kosong, kasih eror 404
    if len(df) == 0 :
        # untuk mengasih respon eror
        raise HTTPException(status_code=404, detail="Data Tidak Di Temukan!")

    # kasih response
    return df.to_dict(orient="records")


# @app.post(...)
# async def createProfile():
#     pass


# @app.patch(...)
# async def updateProfile():
#     pass


# @app.delete(...)
# async def deleteProfile():
#     pass
