import qrcode as qr

img = qr.make('https://www.youtube.com/channel/UCW5YeuERMmlnqo4oq8vwUpg')
img.save("youtube_qr.png")
