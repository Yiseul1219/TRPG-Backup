import customtkinter as ctk
import clipboard
import time
import webbrowser
import webview
import time

global data

root = ctk.CTk()
root.geometry("720x450")
root.title("TRPG 백업 프로그램")
root.grid_columnconfigure((0,1), weight=1)
root.grid_rowconfigure(0, weight=1)
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


def text_change(message):
    alart_text.configure(text=message)
    root.after(1000, lambda: alart_text.configure(text=""))
    
def on_click_help():
    webbrowser.open_new('https://www.notion.so/TRPG-28e6d7ced8b3807ab544c58e1866fae6?source=copy_link')
    
def on_click_memo():
    clipboard.copy("data:text/html, <html contenteditable>")
    text_change("메모장 링크 복사 완료")

def on_click_pre():
    global data
    webview.create_window('preview', html=data)
    webview.start()
    

def on_click_copy():
    global data
    data = clipboard.paste()
    text_change("로그 불러오기 완료")

def on_click_output():
    output_frame.lift()

def on_click_file():
    file_frame.lift()

def on_click_f():
    if file_enter.get() != "":
        file_output()
    else:
        text_change("파일 이름을 지정해주세요")

def file_output():
    global data
    save_filename = file_enter.get()+".html"
    w=open(save_filename,'w')
    w.write(data)
    w.close()
    text_change("파일 저장 완료")
    data_frame.lift()

def on_click_paste():
    global data
    clipboard.copy(data)
    text_change("로그 내보내기 완료")
    data_frame.lift()

def on_click_trans():
    trans_frame2.lift()

def on_click_trans2():
    if color_check.get() == 1:
        color_trans()
        
    elif image_check.get() == 1:
        image_trans()
    else:    
        trans()

def color_trans():
    global data 
    data = data.replace("background-color: rgb(177, 217, 250);","background: rgb(225, 225, 225);")
    data = data.replace("background-color: rgb(211, 229, 245);","background: rgb(241, 241, 241);")
    data = data.replace("background-color: #b1d9fa;","background: rgb(225, 225, 225);")
    data = data.replace("background-color: #d3e5f5;","background: rgb(241, 241, 241);")
    if image_check.get() == 1:
       image_trans()
    else:
        trans()
    
def image_trans():
    trans_frame3.lift()

def on_click_trans3():
    global data
    data = data.replace(image1.get(),image2.get())
    text_change("이미지 변환 완료")
    if image_rep_check.get() == 1:
        on_click_trans3()
    else:
        trans()

    
def trans():
    global data
    if data not in "background: rgb(255, 255, 255); width: 100%;":
        temp = data.split('background: rgb(255, 255, 255); width: ')
        dice = temp[1].split('px')
        dice = "background: rgb(255, 255, 255); width: "+dice[0]+"px;"
        data = data.replace(dice,"background: rgb(255, 255, 255); width: 100%;")
    text_change("로그 변환 완료")
    trans_frame1.lift()
    


alart_text = ctk.CTkLabel(root, text="",font=("Arial",15))
alart_text.grid(row=1,column=0,pady=20,sticky="ew",columnspan=2)

label = ctk.CTkLabel(root, text="TRPG 백업 프로그램",font=("Arial",20))
label.grid(row=0,column=0,pady=20,sticky="ew",columnspan=2)

file_frame = ctk.CTkFrame(root)
file_frame.grid(row=2, column=0, padx=(0,20), pady=(30, 0), sticky="nsew")
file_enter = ctk.CTkEntry(file_frame,placeholder_text="파일 이름")
file_enter.pack(pady=20)
file_button = ctk.CTkButton(file_frame,text = "내보내기",command = on_click_f)
file_button.pack(pady=20)

output_frame = ctk.CTkFrame(root)
output_frame.grid(row=2, column=0, padx=(0,20), pady=(30, 0), sticky="nsew")
paste_button = ctk.CTkButton(output_frame,text = "복사하기",command=on_click_paste)
paste_button.pack(pady=20)
fout_button = ctk.CTkButton(output_frame,text = "파일로 출력하기",command = on_click_file)
fout_button.pack(pady=20)


data_frame = ctk.CTkFrame(root)
data_frame.grid(row=2, column=0, padx=(0,20), pady=(30, 0), sticky="nsew")
copy_button = ctk.CTkButton(data_frame,text="불러오기",command=on_click_copy)
copy_button.pack(pady=20)
output_button = ctk.CTkButton(data_frame,text="내보내기",command=on_click_output)
output_button.pack(pady=10)


trans_frame2 = ctk.CTkFrame(root)
trans_frame2.grid(row=2, column=1, padx=(0,20), pady=(30, 0), sticky="nsew")
trans_frame3 = ctk.CTkFrame(root)
trans_frame3.grid(row=2, column=1, padx=(0,20), pady=(30, 0), sticky="nsew")
trans_frame1 = ctk.CTkFrame(root)
trans_frame1.grid(row=2, column=1, padx=(0,20), pady=(30, 0), sticky="nsew")

trans_button = ctk.CTkButton(trans_frame1,text="텍스트 변환",command=on_click_trans)
trans_button.pack(pady=20)
color_check = ctk.CTkCheckBox(trans_frame2,text="색깔 변환")
color_check.pack(pady=10)
image_check = ctk.CTkCheckBox(trans_frame2,text="이미지 링크 변환")
image_check.pack(pady=10)
trans2_button = ctk.CTkButton(trans_frame2,text="변환하기",command=on_click_trans2)
trans2_button.pack(pady=10)

image1 = ctk.CTkEntry(trans_frame3,placeholder_text="기존 링크")
image1.pack(pady=10)
image2 = ctk.CTkEntry(trans_frame3,placeholder_text="변환할 링크")
image2.pack(pady=10)
image_rep_check = ctk.CTkCheckBox(trans_frame3,text="변환 반복")
image_rep_check.pack(pady=10)
image_button = ctk.CTkButton(trans_frame3,text="변환하기",command=on_click_trans3)
image_button.pack(pady=10)


info_frame=ctk.CTkFrame(root)
info_frame.grid(row=4,column=0,padx=10,pady=(10,10), sticky="nsew",columnspan=2)
memo_button = ctk.CTkButton(info_frame,text="창 띄우기",command=on_click_memo)
memo_button.grid(row=0,column=0,padx=10,pady=(10,10),sticky="ns")
pre_button = ctk.CTkButton(info_frame,text="미리보기",command=on_click_pre)
pre_button.grid(row=0,column=1,padx=10,pady=(10,10))
help_button = ctk.CTkButton(info_frame,text = "가이드 바로 가기",command=on_click_help)
help_button.grid(row=0,column=2,padx=10,pady=(10,10))



root.mainloop()
#pyinstaller --onefile --noconsole backup.py
