import os
import time
import requests
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

def fetch_bing_image_urls(query, max_links_to_fetch, wd, sleep_between_interactions=1):
    search_url = f"https://www.bing.com/images/search?q={query}&form=HDRSC2"
    wd.get(search_url)
    image_urls = set()

    time.sleep(2)  # wait for page to fully load

    thumbnails = wd.find_elements(By.CSS_SELECTOR, "img.mimg")  # ✅ Updated selector for thumbnails

    print(f"Found {len(thumbnails)} image thumbnails for '{query}'.")

    for thumbnail in thumbnails:
        try:
            src = thumbnail.get_attribute("src")
            if src and src.startswith("http"):
                image_urls.add(src)
                print("✅ Found image:", src)
        except Exception as e:
            print("⚠️ Could not get image src:", e)

        if len(image_urls) >= max_links_to_fetch:
            break

    return image_urls

def persist_image(folder_path, url, counter):
    try:
        image_data = requests.get(url, timeout=10).content
        with open(os.path.join(folder_path, f"image_{counter}.jpg"), 'wb') as f:
            f.write(image_data)
        print(f"✅ Saved image {counter} from {url}")
    except Exception as e:
        print(f"❌ Failed to download {url} - {e}")

def search_and_download_bing(search_term, driver_path='chromedriver.exe', target_path='./images', number_images=10):
    target_folder = os.path.join(target_path, '_'.join(search_term.lower().split()))
    if not os.path.exists(target_folder):
        os.makedirs(target_folder)

    service = Service(driver_path)
    with webdriver.Chrome(service=service) as wd:
        image_urls = fetch_bing_image_urls(search_term, number_images, wd)

    for i, url in enumerate(image_urls):
        persist_image(target_folder, url, i)

# === Change the search term here ===
search_term = "elon musk"
search_and_download_bing(search_term, number_images=10)
