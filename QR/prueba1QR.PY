import qrcode

def ingresenum():
    numero_IDENTIFICACION = input("Ingrese su numero de identificacion ciudadana ")
    return numero_IDENTIFICACION



def generate_qr(data, filename='qrcode.png'):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=5,
    )
    qr.add_data(data)
    qr.make(fit=True)
    
    img = qr.make_image(fill='black', back_color='white')
    img.save(filename)
    print(f"Código QR guardado como {filename}")

numero_IDENTIFICACION=ingresenum()
generate_qr(numero_IDENTIFICACION)
