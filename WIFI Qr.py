import qrcode


ssid = "realme narzo 20"        
password = "pvegcgw5"  
encryption = "WPA"         # network type

#  format
wifi_data = f"WIFI:T:{encryption};S:{ssid};P:{password};;"


qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=5,
    border=5,
)
qr.add_data(wifi_data)
qr.make(fit=True)


img = qr.make_image(fill_color="black", back_color="white")


img.save("wifihome_qr.png")
img.show()

print("✅ WiFi QR Code generated as home wifi_qr.png")
