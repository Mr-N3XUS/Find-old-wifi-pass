import subprocess
import re

def get_wifi_profiles():
    """دریافت لیست پروفایل‌های ذخیره شده"""
    try:
        result = subprocess.run(
            ['netsh', 'wlan', 'show', 'profiles'],
            capture_output=True, text=True, encoding='utf-8'
        )
        profiles = re.findall(r'All User Profile\s*:\s*(.+)', result.stdout)
        return [p.strip() for p in profiles]
    except Exception as e:
        return []

def get_wifi_password(profile_name):
    """دریافت رمز WiFi برای یک پروفایل خاص"""
    try:
        result = subprocess.run(
            ['netsh', 'wlan', 'show', 'profile', f'name={profile_name}', 'key=clear'],
            capture_output=True, text=True, encoding='utf-8'
        )
        password = re.search(r'Key Content\s*:\s*(.+)', result.stdout)
        return password.group(1).strip() if password else None
    except Exception as e:
        return None

def show_all_wifi_passwords():
    """نمایش تمام رمزهای ذخیره شده"""
    profiles = get_wifi_profiles()
    
    print("=" * 50)
    print("📡 wifi list you was connected and password")
    print("=" * 50)
    
    for profile in profiles:
        password = get_wifi_password(profile)
        if password:
            print(f"🔹 SSID: {profile}")
            print(f"   🔑 pass: {password}")
            print("-" * 30)
        else:
            print(f"🔹 SSID: {profile} (بدون رمز ذخیره شده)")
            print("-" * 30)

if __name__ == "__main__":
    show_all_wifi_passwords()