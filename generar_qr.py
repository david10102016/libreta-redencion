# Genera qr.png y qr.svg con la URL definitiva del sitio.
# Uso:  pip install qrcode pillow
#       python generar_qr.py https://TU-PROYECTO.vercel.app
import sys
import qrcode
import qrcode.image.svg

url = sys.argv[1] if len(sys.argv) > 1 else "https://libreta-redencion.vercel.app"

qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=20, border=4)
qr.add_data(url)
qr.make(fit=True)
qr.make_image(fill_color="black", back_color="white").save("qr.png")

qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage).save("qr.svg")
print("QR generado para:", url)
