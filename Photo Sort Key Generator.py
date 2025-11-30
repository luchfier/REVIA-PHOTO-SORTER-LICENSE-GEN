# ================================================
#  PhotoSorter v1.1 PRO - License Generator
#  Khusus dipakai developer (Revia)
#  Input: HWID dari user
#  Output: License Key seperti: REV-XXXX-XXXX-XXXX-XXXX
# ================================================

import hashlib

LICENSE_SECRET = "REVIA-PRO-2025-SECRET"  # HARUS sama persis dengan di aplikasi


def generate_license(hwid: str) -> str:
    hwid = hwid.strip().upper()
    if not hwid:
        raise ValueError("HWID kosong")

    raw = (hwid + LICENSE_SECRET).encode("utf-8")
    digest = hashlib.sha256(raw).hexdigest().upper()
    base = digest[:16]
    key = "-".join([base[i:i+4] for i in range(0, 16, 4)])
    return f"REV-{key}"


def main():
    print("=== PhotoSorter v1.1 PRO License Generator ===")
    print("Masukkan HWID persis seperti yang muncul di aplikasi.")
    print()

    hwid = input("HWID: ").strip()

    if not hwid:
        print("\n[ERROR] HWID kosong. Coba jalankan ulang dan masukkan HWID yang benar.")
    else:
        try:
            license_key = generate_license(hwid)
            print("\nLicense Key untuk HWID tersebut:")
            print("--------------------------------")
            print(license_key)
            print("--------------------------------")
            print("\nBerikan kode ini ke user.")
            print("User tinggal input di jendela aktivasi PhotoSorter.\n")
        except Exception as e:
            print(f"\n[ERROR] Terjadi kesalahan: {e}")

    input("\nTekan ENTER untuk menutup...")
    

if __name__ == "__main__":
    main()
