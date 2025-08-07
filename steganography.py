
from PIL import Image
from cryptography.fernet import Fernet
import base64
import hashlib

def generate_key(password):
    return base64.urlsafe_b64encode(hashlib.sha256(password.encode()).digest())

def encrypt_message(message, password):
    key = generate_key(password)
    return Fernet(key).encrypt(message.encode())

def decrypt_message(encrypted_message, password):
    key = generate_key(password)
    return Fernet(key).decrypt(encrypted_message).decode()

def hide_message(image_path, message, password, output_path):
    img = Image.open(image_path).convert('RGB')
    encrypted = encrypt_message(message, password)
    binary = ''.join([format(byte, '08b') for byte in encrypted])

    pixels = list(img.getdata())
    new_pixels = []

    bin_index = 0
    for pixel in pixels:
        r, g, b = pixel
        if bin_index < len(binary):
            r = (r & ~1) | int(binary[bin_index])
            bin_index += 1
        if bin_index < len(binary):
            g = (g & ~1) | int(binary[bin_index])
            bin_index += 1
        if bin_index < len(binary):
            b = (b & ~1) | int(binary[bin_index])
            bin_index += 1
        new_pixels.append((r, g, b))

    img.putdata(new_pixels)
    img.save(output_path)

def extract_message(image_path, password):
    img = Image.open(image_path).convert('RGB')
    pixels = list(img.getdata())

    binary = ''
    for pixel in pixels:
        for color in pixel:
            binary += str(color & 1)

    bytes_data = [binary[i:i+8] for i in range(0, len(binary), 8)]
    data = bytearray()
    for b in bytes_data:
        data.append(int(b, 2))

    try:
        decrypted = decrypt_message(bytes(data), password)
        return decrypted
    except:
        return "Decryption failed. Wrong password or corrupted image."
