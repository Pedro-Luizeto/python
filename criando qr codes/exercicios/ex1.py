import qrcode
from time import sleep

redes_sociais = {
    "instagram": "https://www.instagram.com/pedro_luizeto/",
    "youtube": "https://www.youtube.com/@PedroLUIZETO",
    "github": "https://github.com/Pedro-Luizeto"
}

instagram_qr = qrcode.make(redes_sociais["instagram"])
instagram_qr.save('instagram_qr.png')

youtube_qr = qrcode.make(redes_sociais["youtube"])
youtube_qr.save('youtube_qr.png')

github_qr = qrcode.make(redes_sociais["github"])
github_qr.save('github_qr.png')

