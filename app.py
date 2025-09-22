import os #使用os模組時，一定要先呼叫 import os

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".doc", ".docx", ".txt"],
    "Music": [".mp3", ".wav"],
    # ... 可以自己增加更多分類
}
for folder in list(file_types.keys()) + ["Others"]:
     # .keys() 是字典的方法，用來取得這個字典的所有鍵（key）

    os.makedirs(os.path.join("C:/python/Downloads", folder), exist_ok=True)
     #用來把多個路徑字串合併成一個完整路徑，而且會自動加上正確的路徑分隔符號

print(os.listdir("C:/python/Downloads"))
#os.listdir 會回傳指定目錄第一層裡的檔名(子資料夾)名稱的清單
# \ 有「跳脫字元」的作用，路徑使用 / 會比較好

print(os.path.exists("C:/python/Downloads"))
#os.path.exists用來檢查某個路徑(檔案或資料夾是否存在

os.makedirs("C:/python/Downloads" , exist_ok = True)
#os.makedirs() 是「執行動作」的函式，不回傳結果

downloads = "C:/python/Downloads"#先存成變數
for a in os.listdir("C:/python/Downloads"):
#用os.listdir回傳目錄第一層裡的檔名(子資料夾)名稱，並做迴圈

    src = os.path.join(downloads,a)#先定義來源路徑

    if not os.path.isfile(src):# not會把布林值反轉，也就是「如果不是檔案」，這個條件就成立
        #os.path.isfile(scr) 判斷src這個路徑是不是一個檔案，是True/不是False
        continue
        #跳過這次迴圈的剩餘程式，資料夾或其他非檔案的東西不會被搬動

    name,ext = os.path.splitext(a)
    #用 os.path.splitext 拆出檔名和副檔名並印出

    ext = ext.lower()#先轉小寫，再判斷分類

    moved=False#設為False，表示這個檔案還沒被分類搬動過

    print("檔名:",name)#輸出檔名
    print("副檔名:",ext)#輸出檔名

    for folder,exts in file_types.items():
        #.items() 是 字典的方法，用來取得字典裡 所有的鍵值對
        #folder是資料夾
        if ext in exts:
        #如果檔案副檔名(ext)在這個分類(exts)的列表裡，就把檔案搬到對應資料夾
            src = os.path.join(downloads, a)# 是要搬動的檔案的原本位置，定義來源路徑
            dst = os.path.join(downloads,folder,a)#是檔案搬動後的目標位置
            os.rename(src, dst)  # 搬檔案到對應資料夾
            moved = True
            break
    if not moved:
        src = os.path.join(downloads,a)
        dst = os.path.join(downloads,"Others",a)
        os.rename(src,dst) 
print("檔案分類完成！")
#需在cmd中執行，輸入C:/Users/ytian/AppData/Local/Programs/Python/Python313/python.exe c:/python/python_app.py

