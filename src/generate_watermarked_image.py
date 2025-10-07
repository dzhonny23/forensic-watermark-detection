from PIL import Image
import numpy as np
import os

def hide_message_lsb(image_path, message, output_path):
    # Загружаем изображение
    image = Image.open(image_path).convert("RGB")
    data = np.array(image)

    # Конвертируем сообщение в двоичный вид
    bits = ''.join(format(ord(c), '08b') for c in message)
    bits += '00000000'  # маркер конца строки

    flat = data.flatten()

    if len(bits) > len(flat):
        raise ValueError("Message too long for this image!")

    # Скрываем биты в младших разрядах
    for i in range(len(bits)):
        flat[i] = np.uint8((int(flat[i]) & ~1) | int(bits[i]))


    # Превращаем обратно в изображение
    encoded = flat.reshape(data.shape)
    encoded_img = Image.fromarray(encoded)
    encoded_img.save(output_path)
    print(f" Watermarked image saved: {output_path}")

if __name__ == "__main__":
    os.makedirs("test_images", exist_ok=True)

    # Базовое изображение (если его нет — создаем простое)
    base_img = "test_images/base.png"
    if not os.path.exists(base_img):
        Image.new("RGB", (300, 300), color=(120, 150, 200)).save(base_img)

    # Скрываем сообщение
    hide_message_lsb(base_img, "FOR_TEST_PURPOSES", "test_images/watermarked.png")
