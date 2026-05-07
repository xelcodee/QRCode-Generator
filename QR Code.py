import qrcode
import os

qr = qrcode.QRCode(version=1,
                   error_correction=qrcode.constants.ERROR_CORRECT_L,
                   box_size=20,
                   border=2)


qr.add_data('https://claude.com')
qr.make(fit=True)

img = qr.make_image(fill_color='black', back_color='white')

folder = r"C:\Users\user\OneDrive\Documents\Coding\QR Code Generator"
os.makedirs(folder, exist_ok=True)

filename = input("Enter the Filename ")
full_path = os.path.join(folder, filename + ".png")

img.save(full_path)
print(f"QR code saved to: {full_path}")
