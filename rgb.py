import cv2
import numpy as np
import matplotlib.pyplot as plt

try:
    image_bgr = cv2.imread('foto.jpg')
    if image_bgr is None:
        raise FileNotFoundError("File gambar tidak ditemukan.")
except FileNotFoundError as e:
    print(e)
    exit()

image_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)

b, g, r = cv2.split(image_bgr)

min_r = np.min(r)
max_r = np.max(r)
mean_r = np.mean(r)

min_g = np.min(g)
max_g = np.max(g)
mean_g = np.mean(g)

min_b = np.min(b)
max_b = np.max(b)
mean_b = np.mean(b)

print("--- Statistik Intensitas ---")
print(f"Merah (R): Min={min_r:.2f}, Max={max_r:.2f}, Mean={mean_r:.2f}")
print(f"Hijau (G): Min={min_g:.2f}, Max={max_g:.2f}, Mean={mean_g:.2f}")
print(f"Biru (B): Min={min_b:.2f}, Max={max_b:.2f}, Mean={mean_b:.2f}")

fig, axes = plt.subplots(1, 4, figsize=(15, 5))
plt.style.use('seaborn-v0_8-dark')

axes[0].imshow(image_rgb)
axes[0].set_title('Gambar Asli')
axes[0].axis('off')

axes[1].imshow(r, cmap='gray')
axes[1].set_title(f"Merah (R)\nMin:{min_r:.2f}, Max:{max_r:.2f}, Mean:{mean_r:.2f}")
axes[1].axis('off')

axes[2].imshow(g, cmap='gray')
axes[2].set_title(f"Hijau (G)\nMin:{min_g:.2f}, Max:{max_g:.2f}, Mean:{mean_g:.2f}")
axes[2].axis('off')

axes[3].imshow(b, cmap='gray')
axes[3].set_title(f"Biru (B)\nMin:{min_b:.2f}, Max:{max_b:.2f}, Mean:{mean_b:.2f}")
axes[3].axis('off')

plt.tight_layout()
plt.show()

