# ===============================
# Google Drive マウント
# ===============================
from google.colab import drive
drive.mount('/content/drive')

# ===============================
# ライブラリ
# ===============================
from PIL import Image
import random
import os

# ===============================
# フォルダ設定
# ===============================
PNG_DIR = "/content/drive/MyDrive/delivery_PNG"
OUT_DIR = "/content/drive/MyDrive/delivery_view"

os.makedirs(OUT_DIR, exist_ok=True)

# ===============================
# ASCIIマップ
# ===============================
map_data = [
"ｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎ",
"ｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎ",
"ｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎ",
"ｎｎｎ■■■■・・◆◆◆◆・・受■■■ｎｎｎ",
"ｎｎｎ■■■■・・◆◆◆◆・・■■■■ｎｎｎ",
"ｎｎｎ■■■■・ｓ◆◆◆◆・Ｓ■■■■ｎｎｎ",
"ｎｎｎ■■■■・・◆◆◆◆・・■■■■ｎｎｎ",
"ｎｎｎ■■■■・②＃＃＃＃・・■■■■ｎｎｎ",
"ｎｎｎＢ■■■・・＃＃＃＃②・Ａ■■■ｎｎｎ",
"ｎｎｎ・・・・・・◆◆◆◆・・・・・・ｎｎｎ",
"ｎｎｎ・ｓ・①・・◆◆◆◆・・・①・Ｓｎｎｎ",
"ｎｎｎ◆◆＃＃◆◆◆◆◆◆◆◆＃＃◆◆ｎｎｎ",
"ｎｎｎ◆◆＃＃◆◆◆◆◆◆◆◆＃＃◆◆ｎｎｎ",
"ｎｎｎ◆◆Ｚ＃◆◆◆◆◆◆◆◆＃ｚ◆◆ｎｎｎ",
"ｎｎｎ◆◆＃＃◆◆◆◆◆◆◆◆＃＃◆◆ｎｎｎ",
"ｎｎｎ・Ｓ①・・・◆◆◆◆・・①・・・ｎｎｎ",
"ｎｎｎ・・・・・・◆◆◆◆・・・ｓ・・ｎｎｎ",
"ｎｎｎＣ■■■・②＃ｚ＃＃・・■■■■ｎｎｎ",
"ｎｎｎ■■■■・・＃＃＃＃②・■■■■ｎｎｎ",
"ｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎ",
"ｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎ",
"ｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎｎ"
]

MAP_SIZE = 22
TILE = 100

# ===============================
# ASCII→PNG対応
# ===============================
png_table = {

"◆":"road.png",
"＃":"zebra.png",
"・":"sidewalk.png",
"■":"building.png",

"受":"delivery_center.png",

"Ａ":"point_A.png",
"Ｂ":"point_B.png",
"Ｃ":"point_C.png",

"①":"signal_1_blue.png",
"②":"signal_2_blue.png",

"ｚ":"blurry_person_zebra.png",
"Ｚ":"person_zebra.png",
"ｓ":"blurry_person_sidewalk.png",
"Ｓ":"person_sidewalk.png",

"ｎ":"nothing.png"
}

# ===============================
# Map_ASCII
# ===============================
def Map_ASCII(row,col):

    if row < 0 or col < 0 or row >= MAP_SIZE or col >= MAP_SIZE:
        return "ｎ"

    return map_data[row][col]

# ===============================
# ASCII→PNG
# ===============================
def ASCII_To_Png(ch):

    file = png_table[ch]
    path = os.path.join(PNG_DIR,file)

    return Image.open(path).convert("RGBA")

# ===============================
# 7×7ビュー生成
# ===============================
def build_view(row,col):

    canvas = Image.new("RGBA",(700,700))

    for j in range(-3,4):
        for i in range(-3,4):

            ch = Map_ASCII(row+j,col+i)

            tile = ASCII_To_Png(ch)

            x = (i+3)*TILE
            y = (j+3)*TILE

            canvas.paste(tile,(x,y),tile)

    robot = Image.open(os.path.join(PNG_DIR,"robot_N.png")).convert("RGBA")

    canvas.paste(robot,(300,300),robot)

    return canvas

# ===============================
# ランダム選択
# ===============================
invalid = set(["◆","■","ｚ","Ｚ","ｓ","Ｓ","ｎ"])

points = []

while len(points) < 10:

    r = random.randint(0,21)
    c = random.randint(0,21)

    if map_data[r][c] in invalid:
        continue

    points.append((r,c))

# ===============================
# 生成
# ===============================
for i,(r,c) in enumerate(points):

    img = build_view(r,c)

    path = os.path.join(OUT_DIR,f"view_{i}.png")

    img.save(path)

    print("saved:",path)