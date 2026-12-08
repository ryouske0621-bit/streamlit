import tkinter as tk
from tkinter import ttk
import re
import time

label = None

gekirin_counter = 0
motamota_second = 0

print("ok")

manuke = ["?", "？", "❓", "⁈", "⁇", "¿", "‽", "❔", ]

wrecking_ball = (
        r"(レ|ﾚ|ㇾ|㋹|れ|re)"
        r"(ッ|ｯ|っ|ツ|㋡|つ|ﾂ|k|ltu|xtu)"
        r"(キ|ｷ|㋖|き|ki)"
        r"(ン|ﾝ|ん|n|nn)"
        r"(グ|ｸﾞ|ぐ|gu)" 
        r"(\s|・|･)?"
        r"(ボ|ﾎﾞ|ぼ|bo)"
        r"(オ|ｵ|㋔|お|ォ|ぉ|ー|-|ｰ|―|～|￣|—|⁻|₋|⊖|⊝|o|oo|lo|xo)?"
        r"(ル|ﾙ|ㇽ|㋸|る|ru)"
    )

tekkyu = (
        r"(て|テ|ﾃ|㋢|te)"
        r"(っ|ッ|ｯ|k|ltu|xtu|つ|ツ|ﾂ|㋡|tu)"
        r"(き|キ|ｷ|㋖|ki|k)"
        r"(ゅ|ュ|ｭ|ゆ|ユ|ﾕ|yu|xyu|lyu)"
        r"(う|ウ|ｳ|ぅ|ゥ|ｩ|u)?"
    )

tekkyu2 = (
        r"(w)"
        r"(r)"
        r"(e)"
        r"(c)"
        r"(k)"
        r"(i)"
        r"(n)"
        r"(g)"
        r"(\s|・|･)?"
        r"(b)"
        r"(a)"
        r"(l)"
        r"(l)"
    )

tekkyu3 = (
        r"(鉄)"
        r"(球|きゅう|キュウ|きゅ|キュ|kyu|kyuu)"
    )
tekkyu4 = (
        r"(てっ|テッ|てつ|テツ|tek|tetu|textu|teltu)"
        r"(球)"
)
ken = ["剣", "けん", "ケン","ken","sword","ソード", "けン", "ケん"]

# 流儀ボタンを押したとき
def on_rbutton_click():
    global label
    if label is not None:
        label.destroy()  # 既存のラベルを削除
        label = None
    if label is None:
        label = tk.Label(root, text='流儀ィィッ！！')
        label.pack()

# 鉄球ボタンを押したとき
def on_tbutton_click():
        global label
        global gekirin_counter
        user_input = entry.get().strip() # user_input定義
        last_three = user_input[-3:] if len(user_input) >= 3 else user_input
        match_tekkyu = re.search(tekkyu, user_input, re.IGNORECASE)
        match_ball = re.search(wrecking_ball, user_input, re.IGNORECASE)
        match_tekkyu2 = re.search(tekkyu2, user_input, re.IGNORECASE)
        match_tekkyu3 = re.search(tekkyu3, user_input, re.IGNORECASE)
        match_tekkyu4 = re.search(tekkyu4, user_input, re.IGNORECASE)
        if label is not None:
            label.destroy()  # 既存のラベルを削除
            label = None
        if label is None:
            if not user_input:
                label = tk.Label(root, text="だが未回答が逆に妹の夫の逆鱗に触れた！") # 未回答感知
                gekirin_counter += 1  # カウンタを1増加
                counter_label.config(text=f"逆鱗カウンター: {gekirin_counter}")  # ラベルにカウントを表示
            elif any(aho in last_three for aho in manuke):
                label = tk.Label(root, text="おっと 会話が成り立たないアホがひとり登場～～\n質問文に対し質問文で答えるとテスト0点なの知ってたか？マヌケ")
            elif match_tekkyu:
                label = tk.Label(root, text="当然！「鉄球」だッ！") #tekkyu
            elif match_ball:
                label = tk.Label(root, text="当然！「鉄球」だッ！") #wrecking_ball
            elif match_tekkyu2:
                label = tk.Label(root, text="当然！「鉄球」だッ！") #tekkyu2
            elif match_tekkyu3:
                label = tk.Label(root, text="当然！「鉄球」だッ！") #tekkyu3
            elif match_tekkyu4:
                label = tk.Label(root, text="当然！「鉄球」だッ！") #tekkyu4
            elif any(buki in user_input for buki in ken):
                label = tk.Label(root, text="当然！「剣」だッ！")
            else:
                label = tk.Label(text=f"だがその{user_input}が妹の夫の逆鱗に触れた！")
                gekirin_counter += 1  # カウンタを1増加
                counter_label.config(text=f"逆鱗カウンター: {gekirin_counter}")  # ラベルにカウントを表示
            label.pack()

#決闘ボタンを押したとき
def on_kbutton_click():
    global label
    global gekirin_counter
    if label is not None:
        label.destroy()  # 既存のラベルを削除
        label = None
    gekirin_counter = 0
    counter_label.config(text=f"逆鱗カウンター: {gekirin_counter}")  # ラベルにカウントを表示

#国外追放ボタンを押したとき
def on_kobutton_click():
    global root
    root.destroy()

#妹の夫の逆鱗に触れたとき
def on_gbutton_click():
    global label
    global gekirin_counter
    if label is not None:
        label.destroy()  # 既存のラベルを削除
        label = None
    if label is None:
        label = tk.Label(root, text='妹の夫の逆鱗に触れた！')
        label.pack()
    gekirin_counter += 1  # カウンタを1増加
    counter_label.config(text=f"逆鱗カウンター: {gekirin_counter}")  # ラベルにカウントを表示




# ウィンドウの作成
root = tk.Tk()
root.title("ウェカピポの妹の夫のウィンドウ")  # タイトルを設定
root.geometry("400x300")  # ウィンドウのサイズ (幅x高さ)

#質問文
setumei = tk.Label(root, text="ああ......武器は剣なのか？")
setumei.pack()
setumei.config(font=10)

#質問文
motamota = tk.Label(root, text=f"もたもた秒数{motamota_second}")
motamota.pack()
motamota.place(x=60, y=60)


# 入力フィールド
entry = tk.Entry(root, width=40)
entry.pack()
entry.place(x=40, y=65)

# 鉄球ボタンの作成
tbutton = tk.Button(root, text="鉄球ボタン", command=on_tbutton_click)
tbutton.pack()  # ボタンをウィンドウに配置
tbutton.place(x=300, y=60)

# 流儀ボタンの作成
rbutton = tk.Button(root, text="流儀ボタン", command=on_rbutton_click)
rbutton.pack()  # ボタンをウィンドウに配置
rbutton.place(x=300, y=90)

# 決闘ボタンの作成
kbutton = tk.Button(root, text="決闘ボタン", command=on_kbutton_click)
kbutton.pack()  # ボタンをウィンドウに配置
kbutton.place(x=300, y=120)

# 国外追放ボタンの作成
kobutton = tk.Button(root, text="国外追放ボタン", command=on_kobutton_click)
kobutton.pack()
kobutton.config(bg="red", font=("Arial", 10))
kobutton.place(x=140,y=250)

# 逆鱗カウンターの作成
counter_label = tk.Label(root, text=f"逆鱗カウンター: {motamota_second}")
counter_label.pack()
counter_label.place(x=115,y=200)
counter_label.config(font=10)

# 妹の夫の逆鱗
gbutton = tk.Button(root, text="妹の夫の逆鱗", command=on_gbutton_click)
gbutton.pack()
gbutton.config(bg="yellow", font=("Arial", 10))
gbutton.place(x=270,y=250)

# Combobox
wakapipo = tk.StringVar(value="未選択")
combo = ttk.Combobox(root, textvariable=wakapipo)
combo['values'] = ["ウェカピポ", "ウェカピポの妹", "ウェカピポの妹の夫"]
combo.pack(pady=5)
combo.place(x=130, y=140)
combo.destroy() #仮

# キャラ選択のドロップダウンメニュー
wake_up_people = tk.StringVar(value="ウェカピポの妹の夫")
cyara = tk.OptionMenu(root, wake_up_people, "ウェカピポ", "ウェカピポの妹", "ウェカピポの妹の夫")
cyara.pack(pady=5)
cyara.place(x=130, y=170)
cyara.destroy() #仮

# メインループ
root.mainloop()
