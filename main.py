# from fastapi import FastAPI
# from database import engine
# from routers import admin, drivers

# import models
# from routers import auth, admin, vehicles, drivers, licenses, putyovkas, inspections, payments, notifications, stats

# app = FastAPI(title="AvtoLitsenziya Pro API", description="O'zbekiston uchun avtomobil litsenziyasi va putyovka tizimi")

# # DB jadvallarini yaratish
# models.Base.metadata.create_all(bind=engine)

# app = FastAPI()

# # Routerlarni qo'shish
# app.include_router(auth.router)
# app.include_router(admin.router)
# app.include_router(vehicles.router)
# app.include_router(drivers.router)
# app.include_router(admin.router)
# app.include_router(drivers.router)
# app.include_router(licenses.router)
# app.include_router(putyovkas.router)
# app.include_router(inspections.router)
# app.include_router(payments.router)
# app.include_router(notifications.router)
# app.include_router(stats.router)

# @app.get("/")
# def read_root():
#     return {"message": "AvtoLitsenziya Pro API ga xush kelibsiz!"}



from fastapi import FastAPI
from routers import admin, drivers, licenses

app = FastAPI()

app.include_router(admin.router)
app.include_router(drivers.router)
app.include_router(licenses.router)

@app.get("/")
async def root():
    return {"message": "API ishlayapti"}
