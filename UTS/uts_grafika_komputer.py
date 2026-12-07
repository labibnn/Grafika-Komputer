
import tkinter as tk
import math

# =====================================================
# ANIMASI 2D KERETA API DI PERKAMPUNGAN
# Grafika Komputer - Python Tkinter
# =====================================================

W, H = 1000, 560

root = tk.Tk()
root.title("Animasi 2D Kereta Api - Suasana Desa")
root.geometry("1000x560")
root.resizable(False, False)

cv = tk.Canvas(root, width=W, height=H,
               highlightthickness=0)
cv.pack()

mode_waktu = "siang"
posisi = 180
frame = 0
kecepatan = 2.4


# =====================================================
# FUNGSI GAMBAR DASAR
# =====================================================

def rect(x1, y1, x2, y2, warna,
         outline="", width=1, tag="bg"):
    cv.create_rectangle(
        x1, y1, x2, y2,
        fill=warna, outline=outline,
        width=width, tags=tag
    )


def oval(x1, y1, x2, y2, warna,
         outline="", width=1, tag="bg"):
    cv.create_oval(
        x1, y1, x2, y2,
        fill=warna, outline=outline,
        width=width, tags=tag
    )


def line(x1, y1, x2, y2, warna,
         width=1, tag="bg"):
    cv.create_line(
        x1, y1, x2, y2,
        fill=warna, width=width,
        tags=tag
    )


def poly(points, warna, outline="",
         width=1, tag="bg"):
    cv.create_polygon(
        points, fill=warna,
        outline=outline, width=width,
        tags=tag
    )


# =====================================================
# LANGIT SIANG DAN MALAM
# =====================================================


def gambar_langit():
    if mode_waktu == "siang":
        warna_langit = "#87DDF7"
        warna_awan = "#FFFFFF"
        warna_outline = "#D8F3FA"
    else:
        warna_langit = "#142746"
        warna_awan = "#60718B"
        warna_outline = "#435875"

    # Latar langit
    rect(0, 0, W, 280, warna_langit)

    # BINTANG SAAT MALAM
    if mode_waktu == "malam":
        bintang = [
            (45, 35), (145, 110), (260, 45),
            (330, 165), (400, 35), (520, 105),
            (610, 40), (710, 155), (780, 35),
            (950, 45), (965, 155), (550, 190),
            (220, 190), (350, 115), (740, 95)
        ]

        for bx, by in bintang:
            oval(bx, by, bx+4, by+4, "#FFF4BD")

    # MATAHARI SAAT SIANG
    if mode_waktu == "siang":
        pusat_x = 930
        pusat_y = 65

        # Sinar matahari
        for sudut in range(0, 360, 45):
            a = math.radians(sudut)

            x1 = pusat_x + 43 * math.cos(a)
            y1 = pusat_y + 43 * math.sin(a)

            x2 = pusat_x + 60 * math.cos(a)
            y2 = pusat_y + 60 * math.sin(a)

            line(x1, y1, x2, y2, "#FFBF32", 4)

        oval(
            896, 31, 964, 99,
            "#FFE45C", "#F5B82E", 3
        )

    # BULAN SAAT MALAM
    else:
        oval(
            841, 31, 909, 99,
            "#FFF0A6", "#F8E5A0", 1
        )

        oval(
            864, 15, 920, 79,
            warna_langit
        )

    # FUNGSI MENGGAMBAR AWAN
    def awan(x, y, skala=1):
        oval(
            x, y+17*skala,
            x+62*skala, y+48*skala,
            warna_awan, warna_outline, 1
        )

        oval(
            x+24*skala, y,
            x+83*skala, y+48*skala,
            warna_awan, warna_outline, 1
        )

        oval(
            x+52*skala, y+15*skala,
            x+112*skala, y+48*skala,
            warna_awan, warna_outline, 1
        )

        rect(
            x+25*skala, y+25*skala,
            x+83*skala, y+48*skala,
            warna_awan, warna_outline, 1
        )

    # POSISI AWAN YANG SUDAH DIRAPIKAN
    awan(75, 42, 1.0)
    awan(395, 112, 0.9)
    awan(660, 42, 0.9)


# =====================================================
# BUKIT DAN RUMPUT
# =====================================================

def gambar_tanah():
    rect(0, 230, W, H, "#75BD55")

    # Bukit belakang
    poly([
        0, 285, 70, 255, 145, 264,
        225, 225, 310, 250, 395, 238,
        480, 270, 570, 230, 665, 258,
        760, 225, 850, 250, 930, 225,
        1000, 250, 1000, 360, 0, 360
    ], "#42964A")

    # Bukit tengah
    poly([
        0, 305, 100, 278, 190, 292,
        290, 260, 390, 286, 500, 265,
        620, 295, 740, 260, 850, 285,
        1000, 265, 1000, 390, 0, 390
    ], "#57AD4B")

    # Bukit depan
    poly([
        0, 330, 130, 300, 260, 325,
        400, 292, 550, 320, 700, 295,
        850, 320, 1000, 295,
        1000, 450, 0, 450
    ], "#7BCA51")

    rect(0, 385, 1000, 460, "#72BD4B")

    # Rumput kecil
    for x in range(20, 1000, 55):
        y = 370 + (x % 5) * 7
        line(x, y, x-5, y-7, "#438F3C", 2)
        line(x, y, x+5, y-9, "#438F3C", 2)

    # Bunga kecil
    for x, y in [
        (80, 350), (215, 375), (390, 350),
        (550, 375), (730, 350), (910, 370)
    ]:
        oval(x, y, x+7, y+7, "#FFE66B")
        oval(x+6, y+3, x+12, y+10, "#FFF1A1")


# =====================================================
# POHON BESAR DAN RINDANG
# =====================================================

def gambar_pohon(x, y, s=1):

    # Bayangan
    oval(x-48*s, y+30*s,
         x+48*s, y+46*s, "#438B3D")

    # Batang
    poly([
        x-10*s, y+35*s,
        x-7*s, y-45*s,
        x+8*s, y-45*s,
        x+12*s, y+35*s
    ], "#80502F", "#52331F", 2)

    # Cabang
    line(x, y-10*s, x-34*s, y-55*s,
         "#704326", max(2, int(6*s)))

    line(x+3*s, y-18*s, x+35*s, y-58*s,
         "#704326", max(2, int(6*s)))

    line(x, y-35*s, x-12*s, y-80*s,
         "#704326", max(2, int(4*s)))

    # Daun belakang
    oval(x-58*s, y-105*s, x+18*s, y-25*s,
         "#12572E")
    oval(x-28*s, y-135*s, x+48*s, y-40*s,
         "#176B32")
    oval(x+10*s, y-108*s, x+67*s, y-25*s,
         "#155D2C")

    # Daun tengah
    oval(x-60*s, y-88*s, x+10*s, y-20*s,
         "#23843C")
    oval(x-38*s, y-120*s, x+35*s, y-43*s,
         "#299344")
    oval(x-5*s, y-95*s, x+58*s, y-23*s,
         "#24813A")

    # Daun depan
    oval(x-45*s, y-78*s, x+15*s, y-12*s,
         "#35A64A")
    oval(x-18*s, y-108*s, x+38*s, y-35*s,
         "#3EAF4D")
    oval(x+15*s, y-78*s, x+55*s, y-12*s,
         "#2B9742")

    # Pantulan cahaya
    oval(x-30*s, y-95*s, x-13*s, y-78*s,
         "#82DC65")
    oval(x+5*s, y-115*s, x+21*s, y-98*s,
         "#82DC65")
    oval(x+27*s, y-73*s, x+39*s, y-59*s,
         "#72CE56")


# =====================================================
# SEMAK HIAS
# =====================================================

def gambar_semak(x, y, s=1):

    # Bayangan
    oval(x-8*s, y+15*s,
         x+120*s, y+30*s, "#468A3A")

    # Daun belakang
    oval(x, y-20*s, x+42*s, y+23*s, "#176D35")
    oval(x+24*s, y-35*s, x+70*s, y+20*s, "#20833B")
    oval(x+52*s, y-25*s, x+100*s, y+22*s, "#176D35")
    oval(x+78*s, y-15*s, x+122*s, y+23*s, "#23833D")

    # Daun depan
    oval(x-8*s, y-8*s, x+37*s, y+28*s, "#299B46")
    oval(x+20*s, y-15*s, x+63*s, y+28*s, "#38A94A")
    oval(x+48*s, y-10*s, x+91*s, y+28*s, "#2C9743")
    oval(x+78*s, y-5*s, x+119*s, y+28*s, "#36A34A")

    # Daun muda
    oval(x+14*s, y-8*s, x+25*s, y+2*s, "#8BDB65")
    oval(x+54*s, y-13*s, x+65*s, y-2*s, "#9BE46B")
    oval(x+89*s, y-3*s, x+100*s, y+7*s, "#8BDB65")

    # Bunga
    for bx, by in [(12, -18), (68, -25), (105, -15)]:
        oval(
            x+bx*s, y+by*s,
            x+(bx+8)*s, y+(by+8)*s,
            "#FFE36B"
        )
        oval(
            x+(bx+3)*s, y+(by+3)*s,
            x+(bx+6)*s, y+(by+6)*s,
            "#F7A9BD"
        )


# =====================================================
# RUMAH DESA
# =====================================================

def gambar_rumah(x, y, s=1):

    # Bayangan
    oval(x-10*s, y+112*s,
         x+175*s, y+128*s, "#438B3D")

    # Pondasi
    rect(x-5*s, y+108*s,
         x+166*s, y+119*s,
         "#6B4933", "#4B3427", 2)

    # Dinding
    rect(x, y+28*s,
         x+160*s, y+112*s,
         "#AD714A", "#573927", 2)

    # Segitiga rumah
    poly([
        x+5*s, y+34*s,
        x+80*s, y-27*s,
        x+155*s, y+34*s
    ], "#B77A50", "#583927", 2)

    # Atap
    poly([
        x-13*s, y+36*s,
        x+80*s, y-43*s,
        x+173*s, y+36*s,
        x+160*s, y+43*s,
        x+80*s, y-30*s,
        x, y+43*s
    ], "#762B35", "#46202A", 2)

    # Genteng
    for i in range(1, 7):
        t = i / 7
        yy = y - 43*s + 79*s*t
        half_width = 93*s*t

        line(
            x+80*s-half_width, yy,
            x+80*s+half_width, yy,
            "#B94750", max(1, int(2*s))
        )

    # Garis tepi atap
    line(x-10*s, y+36*s,
         x+80*s, y-41*s, "#51242B", 3)

    line(x+80*s, y-41*s,
         x+170*s, y+36*s, "#51242B", 3)

    # Lis kayu
    line(x+5*s, y+39*s,
         x+155*s, y+39*s, "#69412E", 3)

    # Pintu
    rect(x+103*s, y+51*s,
         x+143*s, y+112*s,
         "#70402B", "#42291E", 2)

    oval(x+133*s, y+79*s,
         x+139*s, y+85*s, "#F6D16B")

    # Jendela
    rect(x+17*s, y+52*s,
         x+59*s, y+91*s,
         "#BCECF4", "#583C2C", 3)

    line(x+38*s, y+53*s,
         x+38*s, y+90*s, "#67442E", 2)

    line(x+18*s, y+72*s,
         x+58*s, y+72*s, "#67442E", 2)

    # Ambang jendela
    line(x+13*s, y+94*s,
         x+63*s, y+94*s, "#E2BD8C", 4)

    # Jendela loteng
    rect(x+65*s, y-4*s,
         x+96*s, y+23*s,
         "#BCECF4", "#583C2C", 2)

    line(x+80*s, y-3*s,
         x+80*s, y+22*s, "#67442E", 2)

    # Papan kayu
    for i in range(4):
        yy = y+97*s+i*4*s
        line(x+5*s, yy,
             x+98*s, yy, "#805035", 1)

    # Lampu rumah
    oval(x+148*s, y+59*s,
         x+155*s, y+66*s,
         "#FFE28A", "#704B2D", 1)

    # Teras
    rect(x+96*s, y+112*s,
         x+153*s, y+117*s,
         "#8C5939", "#543622", 1)


# =====================================================
# PALANG PERLINTASAN
# =====================================================

def gambar_perlintasan():

    rect(33, 100, 46, 290, "#252D30")
    rect(27, 100, 52, 112, "#303A3C")

    line(0, 110, 82, 172, "#F5C238", 11)
    line(0, 110, 82, 172, "#272727", 3)

    line(0, 172, 82, 110, "#F5C238", 11)
    line(0, 172, 82, 110, "#272727", 3)

    oval(16, 184, 63, 226, "#242A2C")
    oval(23, 191, 42, 210, "#ED4934")
    oval(44, 191, 57, 210, "#FFDF4B")

    poly([11, 234, 68, 234, 40, 276],
         "white", "#242A2C", 2)

    line(27, 254, 40, 241, "#292929", 4)
    line(40, 241, 53, 254, "#292929", 4)


# =====================================================
# REL KERETA
# =====================================================

def gambar_rel():

    # Bantalan kayu
    for x in range(-15, 1020, 34):
        poly([
            x, 465,
            x+23, 465,
            x+36, 493,
            x+10, 493
        ], "#75472C", "#4B3021", 1)

    # Rel besi
    rect(0, 463, 1000, 470,
         "#424A50", "#252C30", 1)

    line(0, 464, 1000, 464, "#E2E7E8", 2)

    rect(0, 487, 1000, 494,
         "#424A50", "#252C30", 1)

    line(0, 488, 1000, 488, "#E2E7E8", 2)


# =====================================================
# GAMBAR SELURUH LATAR
# =====================================================

def gambar_latar():

    cv.delete("bg")

    gambar_langit()
    gambar_tanah()

    # Rumah sejajar
    gambar_rumah(85, 135, 0.85)
    gambar_rumah(315, 135, 0.85)
    gambar_rumah(545, 135, 0.85)
    gambar_rumah(775, 135, 0.85)

    # Pohon besar di sela rumah
    gambar_pohon(270, 285, 0.90)
    gambar_pohon(500, 285, 0.90)
    gambar_pohon(730, 285, 0.90)
    gambar_pohon(960, 285, 0.90)

    # Semak hias
    gambar_semak(145, 320, 0.85)
    gambar_semak(380, 320, 0.85)
    gambar_semak(615, 320, 0.85)
    gambar_semak(850, 320, 0.85)

    gambar_perlintasan()
    gambar_rel()

    cv.tag_lower("bg")


# =====================================================
# GAMBAR KERETA API
# =====================================================

def gambar_kereta(x, fase):

    tag = "kereta"

    def R(a, b, c, d, warna, outline="", width=1):
        cv.create_rectangle(
            x+a, b, x+c, d,
            fill=warna, outline=outline,
            width=width, tags=tag
        )

    def O(a, b, c, d, warna, outline="", width=1):
        cv.create_oval(
            x+a, b, x+c, d,
            fill=warna, outline=outline,
            width=width, tags=tag
        )

    def L(a, b, c, d, warna, width=1):
        cv.create_line(
            x+a, b, x+c, d,
            fill=warna, width=width,
            tags=tag
        )

    def P(points, warna, outline="", width=1):
        coords = []
        for i in range(0, len(points), 2):
            coords.extend([x+points[i], points[i+1]])

        cv.create_polygon(
            coords, fill=warna,
            outline=outline, width=width,
            tags=tag
        )

    # GERBONG BATU BARA
    P([440, 356, 625, 356, 625, 415, 440, 415],
      "#087AB7", "#283D49", 2)

    R(440, 351, 625, 362, "#D7DFE2", "#47545A", 2)

    for i in range(12):
        bx = 448+i*14
        by = 350-(i % 3)*5

        O(bx, by, bx+19, by+15,
          ["#594B40", "#77604D", "#453D37"][i % 3],
          "#40362F", 1)

    # Roda gerbong
    for wx in [475, 585]:
        O(wx-13, 415, wx+13, 441,
          "#20292E", "#10171B", 2)
        O(wx-7, 421, wx+7, 435,
          "#AEB DC1".replace(" ", ""), "#39474D", 2)
        O(wx-3, 425, wx+3, 431, "#344149")

    # TENDER
    P([295, 366, 430, 366, 430, 414, 295, 414],
      "#858D91", "#39464D", 2)

    R(300, 360, 425, 370, "#B9C3C6", "#4B565C", 2)

    for i in range(9):
        bx = 302+i*14
        by = 358-(i % 3)*6

        O(bx, by, bx+18, by+14,
          ["#49423B", "#66574A", "#78634D"][i % 3],
          "#40372F", 1)

    for wx in [320, 400]:
        O(wx-14, 415, wx+14, 441,
          "#20292E", "#10171B", 2)
        O(wx-7, 421, wx+7, 435,
          "#AEB DC1".replace(" ", ""), "#39474D", 2)
        O(wx-3, 425, wx+3, 431, "#344149")

    L(280, 395, 298, 395, "#222D33", 6)
    L(430, 395, 442, 395, "#222D33", 6)

    # BOILER LOKOMOTIF
    R(60, 345, 230, 409, "#D83B32", "#762B2A", 2)

    O(28, 345, 115, 420,
      "#D83B32", "#722B29", 2)

    # Muka lokomotif
    O(32, 352, 104, 416,
      "#AEB DC3".replace(" ", ""), "#293C46", 3)

    O(42, 362, 94, 406,
      "#243C49", "#E1E7E9", 3)

    O(52, 372, 84, 396,
      "#9DD9E8", "#213C49", 2)

    # Garis boiler
    R(110, 344, 124, 407, "#0879B7", "#17445B", 1)
    R(175, 344, 189, 407, "#0879B7", "#17445B", 1)
    L(65, 361, 220, 361, "#F36B57", 2)

    # Lampu depan
    O(52, 338, 77, 365, "#F9E8A4", "#343A3D", 2)
    O(59, 345, 70, 358, "#FFF7D0")

    # Kisi-kisi depan
    for i in range(5):
        L(22+i*13, 407, 34+i*13, 418, "#A8C0C8", 2)

    # Pijakan bawah
    P([20, 412, 270, 412, 285, 424, 30, 424],
      "#293E49", "#17272E", 2)

    # CEROBONG
    R(88, 288, 117, 350, "#D83B32", "#762B2A", 2)

    P([81, 290, 77, 275, 124, 275, 119, 290],
      "#12547E", "#173C50", 2)

    R(78, 269, 123, 279, "#087AB7", "#173C50", 2)

    # KABIN MASINIS
    P([
        165, 345, 165, 303,
        185, 285, 255, 285,
        282, 305, 282, 411,
        165, 411
    ], "#D83B32", "#762B2A", 3)

    # Atap kabin
    P([
        153, 301, 180, 276,
        250, 276, 293, 297,
        281, 304, 170, 298
    ], "#087AB7", "#173C50", 2)

    # Jendela
    R(183, 305, 210, 341, "#173E56", "#D6EDF1", 3)
    R(226, 302, 255, 341, "#BCECF4", "#24546A", 3)

    L(197, 306, 197, 340, "#8CB9C5", 2)
    L(230, 304, 230, 340, "#8CB9C5", 2)

    # Pintu
    R(256, 343, 279, 407, "#394C55", "#172B36", 2)
    O(260, 370, 266, 376, "#F3D16B")

    R(157, 405, 285, 413, "#253B46", "#17272E", 2)

    # RODA UTAMA
    roda = [105, 165, 225]
    titik = []

    for wx in roda:
        O(wx-22, 397, wx+22, 441,
          "#151E24", "#070E12", 3)

        O(wx-16, 403, wx+16, 435,
          "#C5D1D5", "#34454D", 2)

        O(wx-11, 408, wx+11, 430,
          "#BD3933", "#25353D", 2)

        O(wx-5, 414, wx+5, 424,
          "#DCE7E9", "#33434A", 2)

        px = wx+9*math.cos(fase)
        py = 419+9*math.sin(fase)
        titik.append((px, py))

    # Batang penghubung roda
    for i in range(2):
        x1, y1 = titik[i]
        x2, y2 = titik[i+1]

        L(x1, y1, x2, y2, "#E2E8E9", 5)
        L(x1, y1, x2, y2, "#596970", 2)

    L(35, 423, titik[0][0], titik[0][1],
      "#D8E2E4", 4)

    for px, py in titik:
        O(px-4, py-4, px+4, py+4,
          "#E8EFF0", "#34434A", 1)

    # Roda kecil depan
    for wx in [35, 65]:
        O(wx-11, 414, wx+11, 436,
          "#1B252B", "#080E12", 2)

        O(wx-6, 419, wx+6, 431,
          "#B9C8CD", "#394850", 2)

        O(wx-3, 422, wx+3, 428, "#344149")

    # Tulisan lokomotif
    cv.create_text(
        x+145, 383,
        text="EXPRESS",
        fill="#FFF3D1",
        font=("Arial", 8, "bold"),
        tags=tag
    )

    # Turunkan seluruh kereta agar roda menapak rel
    cv.move("kereta", 0, 22)


# =====================================================
# ASAP KERETA
# =====================================================

def gambar_asap(x, frame):

    for i in range(5):
        naik = (frame*2+i*23) % 105

        sx = x+101+math.sin(frame*0.07+i)*12
        sy = 290-naik
        ukuran = 8+i*2

        warna = [
            "#E5EDF0", "#DCE7EB",
            "#D1DFE4", "#C7D7DD", "#BDCFD6"
        ][i]

        cv.create_oval(
            sx-ukuran, sy-ukuran,
            sx+ukuran, sy+ukuran,
            fill=warna, outline="",
            tags="asap"
        )


# =====================================================
# ANIMASI BERJALAN
# =====================================================

def animasi():

    global posisi, frame

    cv.delete("kereta")
    cv.delete("asap")

    gambar_asap(posisi, frame)
    gambar_kereta(posisi, frame*0.13)

    posisi -= kecepatan
    frame += 1

    if posisi < -650:
        posisi = 1050

    root.after(25, animasi)


# =====================================================
# GANTI SUASANA SIANG DAN MALAM
# =====================================================

def ubah_siang(event=None):
    global mode_waktu

    mode_waktu = "siang"
    gambar_latar()


def ubah_malam(event=None):
    global mode_waktu

    mode_waktu = "malam"
    gambar_latar()


root.bind("d", ubah_siang)
root.bind("D", ubah_siang)
root.bind("n", ubah_malam)
root.bind("N", ubah_malam)


# =====================================================
# JALANKAN PROGRAM
# =====================================================

gambar_latar()
animasi()

root.mainloop()
