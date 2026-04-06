import time
import requests

print("=" * 40)
print("  Testna Python aplikacija")
print("=" * 40)

try:
    response = requests.get("https://api.github.com")
    print(f"GitHub API status: {response.status_code}")
    print("Requests knjiznica deluje!")
except Exception as e:
    print(f"Napaka: {e}")

print("\nAplikacija tece... (vsake 5 sekund)")
counter = 0
while True:
    counter += 1
    print(f"  Korak {counter} - vse deluje!")
    time.sleep(5)
