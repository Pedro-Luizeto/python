import qrcode

img = qrcode.make('https://youtube.com')
img.save('youtube_qr.png')