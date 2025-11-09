from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware
import json 

app = FastAPI()

# 靜態檔案
app.mount("/static", StaticFiles(directory="static"), name="static")

# 模板引擎
templates = Jinja2Templates(directory="templates")


# Session Middleware 設定
app.add_middleware(SessionMiddleware, secret_key="your-secret-key") # 隨機字母

with open("hotels.json", encoding="utf-8") as f:
    hotels_list = json.load(f)
# 用字典去查詢    
hotels = {h["id"]: h for h in hotels_list}

# Home Page
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# login verification
@app.post("/login")
async def login(request: Request, email: str = Form(..., strip=True), password: str = Form(..., strip=True)):
    # email or password 空白 > 錯誤
    if not email or not password:
        return RedirectResponse(
            url="/ohoh?msg=請輸入信箱和密碼",
            status_code=302
        )
            

    # 帳密驗證
    if email == "abc@abc.com" and password == "abc":
        # 登入狀態
        request.session["logged_in"] = True
        return RedirectResponse(url="/member", status_code=302)

    # 帳密錯誤
    return RedirectResponse(
        url="/ohoh?msg=信箱或密碼輸入錯誤",
        status_code=302
    )

# Member Page (成功)
@app.get("/member", response_class=HTMLResponse)
def member(request: Request):
    # 檢查登入狀態
    if not request.session.get("logged_in"):
        return RedirectResponse(url="/", status_code=302)
    
    return templates.TemplateResponse("member.html", {"request": request})

# 登出
@app.get("/logout")
def logout(request: Request):
    # 清除登入狀態
    request.session["logged_in"] = False
    return RedirectResponse(url="/", status_code=302)

# Error Page (失敗)
@app.get("/ohoh", response_class=HTMLResponse)
def error_page(request: Request, msg: str):
    return templates.TemplateResponse("error.html", {"request": request, "msg": msg})

# by hotel page

@app.get("/hotel/{hotel_id}", response_class=HTMLResponse)
def hotel_page(request: Request, hotel_id: int):
    hotel = hotels.get(hotel_id)
    return templates.TemplateResponse("hotel.html", {"request": request, "hotel": hotel})



# 啟動
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", reload=True)

