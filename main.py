# Sample URLs
    # image_url_1: str = 'https://media.istockphoto.com/id/184276818/photo/red-apple.jpg?s=612x612&w=0&k=20&c=NvO-bLsG0DJ_7Ii8SSVoKLurzjmV0Qi4eGfn6nW3l5w=' # NOQA
    # image_url_2: str = 'https://w.wallhaven.cc/full/1p/wallhaven-1p398w.jpg'
    # image_url_3: str = 'https://www.svgrepo.com/show/376344/python.svg'

import os
import requests

#Obtener las extensiones
def get_extensions(image_url: str) -> str | None:
    extensions: list[str] = [".png", ".jpg", ".jpeg", ".gif", ".svg"]

    # 1. Limpiamos la URL primero (si tiene '?', la corta; si no, la deja igual)
    cleaned_image_url = image_url.split("?")[0]

    # 2. Ahora que está limpia garantizado, buscamos la extensión
    for extension in extensions:
        if cleaned_image_url.lower().endswith(extension):
            return extension

    return None


def download_image(image_url: str, name: str, folder: str = "images"):
    """Downloads an image from a URL and saves it to a specified directory."""
    ext = get_extensions(image_url)
    if not ext:
        raise Exception("Image extension could not be located or is unsupported.")

    # Fixed Bug 3: Ensure the target directory exists before saving to prevent FileNotFoundError
    if folder:
        os.makedirs(folder, exist_ok=True)
        # We strip the leading dot from the extension to format cleanly: name.jpg
        image_name = f"{folder}/{name}{ext}"
    else:
        image_name = f"{name}{ext}"

    # Check if image already exists to avoid overwriting data
    if os.path.exists(image_name):
        raise Exception(f"File conflict: '{image_name}' already exists.")

    # Execute binary network stream download
    try:
        response = requests.get(image_url, timeout=15)
        # Raise an exception for bad HTTP status codes (e.g., 404, 500)
        response.raise_for_status()

        with open(image_name, "wb") as handler:
            handler.write(response.content)
            print(f"✅ Successfully downloaded and saved to: {image_name}")

    except requests.exceptions.RequestException as e:
        print(f"❌ Network error downloading image: {e}")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")


if __name__ == '__main__':
    print("📸 --- Automated Image Downloader --- 📸\n")
    input_url = input("Enter image URL: ").strip()
    input_name = input("What would you like to name the image: ").strip()

    # We pass the target folder "images" safely now
    download_image(input_url, input_name, folder="images")