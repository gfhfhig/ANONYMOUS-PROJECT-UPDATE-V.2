#!/usr/bin/env python3
# USMAN ANONYMOUS HACKERS - Terminal Toolkit v2.0
# Educational, privacy-respecting network information utilities.

import json
import os
import socket
import sys
import time
import urllib.request
import urllib.error
from urllib.parse import urlparse

try:
    import phonenumbers
    from phonenumbers import carrier, geocoder, timezone
    PHONE_LIB_AVAILABLE = True
except ImportError:
    PHONE_LIB_AVAILABLE = False

# ANSI terminal colors
GREEN = "\033[92m"
CYAN = "\033[96m"
WHITE = "\033[97m"
YELLOW = "\033[93m"
RED = "\033[91m"
DIM = "\033[2m"
RESET = "\033[0m"
BOLD = "\033[1m"

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def slow_print(text, delay=0.012):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def banner():
    clear_screen()
    print(GREEN + BOLD + r"""
██╗   ██╗███████╗███╗   ███╗ █████╗ ███╗   ██╗
██║   ██║██╔════╝████╗ ████║██╔══██╗████╗  ██║
██║   ██║███████╗██╔████╔██║███████║██╔██╗ ██║
╚██╗ ██╔╝╚════██║██║╚██╔╝██║██╔══██║██║╚██╗██║
 ╚████╔╝ ███████║██║ ╚═╝ ██║██║  ██║██║ ╚████║
  ╚═══╝  ╚══════╝╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝
""" + RESET)
    print(CYAN + BOLD + "             ANONYMOUS HACKERS" + RESET)
    print(YELLOW + "              TERMINAL TOOLKIT v2.0" + RESET)
    print(GREEN + "        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" + RESET)
    print(WHITE + "              DEVELOPED BY USMAN HANIF" + RESET)
    print(GREEN + "        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n" + RESET)

def pause():
    input(WHITE + "\nPress Enter to return to menu..." + RESET)

def get_json(url):
    request = urllib.request.Request(
        url, headers={"User-Agent": "USMAN-ANONYMOUS-HACKERS/2.0"}
    )
    with urllib.request.urlopen(request, timeout=15) as response:
        return json.loads(response.read().decode("utf-8"))

def public_ip_info():
    print(CYAN + "\n[+] PUBLIC IP INFORMATION\n" + RESET)
    try:
        data = get_json("https://ipwho.is/")
        if not data.get("success", False):
            print(RED + "Lookup failed: " + str(data.get("message", "Unknown error")) + RESET)
            return
        connection = data.get("connection") or {}
        timezone_data = data.get("timezone") or {}
        rows = [
            ("IP Address", data.get("ip")),
            ("IP Version", data.get("type")),
            ("Country", data.get("country")),
            ("Region", data.get("region")),
            ("City", data.get("city")),
            ("ISP", connection.get("isp")),
            ("Timezone", timezone_data.get("id")),
        ]
        for label, value in rows:
            print(WHITE + f"{label:<13}: " + GREEN + str(value or "Unavailable") + RESET)
        print(GREEN + "\n[+] LOOKUP COMPLETED" + RESET)
    except Exception as error:
        print(RED + "[!] Network error: " + str(error) + RESET)

def phone_info():
    print(CYAN + "\n[+] PHONE NUMBER METADATA\n" + RESET)
    if not PHONE_LIB_AVAILABLE:
        print(YELLOW + "Phone lookup package is not installed." + RESET)
        print(WHITE + "Install it with: pip install phonenumbers" + RESET)
        return
    number_text = input("Enter number with country code (example +923001234567): ").strip()
    try:
        number = phonenumbers.parse(number_text, None)
        region = geocoder.description_for_number(number, "en") or "Unavailable"
        carrier_name = carrier.name_for_number(number, "en") or "Unavailable"
        zones = ", ".join(timezone.time_zones_for_number(number)) or "Unavailable"
        print()
        print(WHITE + f"International : {phonenumbers.format_number(number, phonenumbers.PhoneNumberFormat.INTERNATIONAL)}" + RESET)
        print(WHITE + f"Country code  : {number.country_code}" + RESET)
        print(WHITE + f"Region        : {region}" + RESET)
        print(WHITE + f"Carrier data  : {carrier_name}" + RESET)
        print(WHITE + f"Time zone     : {zones}" + RESET)
        print(WHITE + f"Possible      : {phonenumbers.is_possible_number(number)}" + RESET)
        print(WHITE + f"Valid format  : {phonenumbers.is_valid_number(number)}" + RESET)
        print(DIM + "Note: This does not identify the owner, live location, or current SIM network." + RESET)
    except phonenumbers.NumberParseException as error:
        print(RED + "Could not parse number: " + str(error) + RESET)

def clean_domain(value):
    value = value.strip()
    if "://" not in value:
        value = "https://" + value
    parsed = urlparse(value)
    host = parsed.hostname
    if not host:
        raise ValueError("Please enter a valid domain, such as example.com")
    return host

def dns_lookup():
    print(CYAN + "\n[+] DNS / HOST LOOKUP\n" + RESET)
    try:
        host = clean_domain(input("Enter domain (example.com): "))
        results = socket.getaddrinfo(host, None)
        addresses = sorted({item[4][0] for item in results})
        print(GREEN + f"\nHost: {host}" + RESET)
        for address in addresses:
            print(WHITE + "IP address: " + GREEN + address + RESET)
    except Exception as error:
        print(RED + "[!] Lookup error: " + str(error) + RESET)

def domain_info():
    print(CYAN + "\n[+] DOMAIN CONNECTION INFORMATION\n" + RESET)
    try:
        host = clean_domain(input("Enter domain (example.com): "))
        print(WHITE + f"Domain      : {host}" + RESET)
        try:
            print(WHITE + f"Canonical   : {socket.getfqdn(host)}" + RESET)
            addresses = sorted({item[4][0] for item in socket.getaddrinfo(host, 443)})
            for address in addresses:
                print(WHITE + f"Resolved IP : {GREEN}{address}{RESET}")
        except socket.gaierror as error:
            print(RED + "DNS resolution failed: " + str(error) + RESET)
        print(DIM + "This is basic DNS information, not domain ownership or private records." + RESET)
    except Exception as error:
        print(RED + "[!] " + str(error) + RESET)

def local_network_info():
    print(CYAN + "\n[+] THIS DEVICE'S LOCAL NETWORK INFO\n" + RESET)
    try:
        hostname = socket.gethostname()
        try:
            local_ip = socket.gethostbyname(hostname)
        except socket.gaierror:
            local_ip = "Unavailable"
        print(WHITE + f"Device hostname : {GREEN}{hostname}{RESET}")
        print(WHITE + f"Local IP        : {GREEN}{local_ip}{RESET}")
        print(DIM + "Local IP is usually private to your Wi-Fi/mobile network." + RESET)
    except Exception as error:
        print(RED + "[!] " + str(error) + RESET)

def about():
    print(CYAN + "\n[+] ABOUT THIS PROJECT\n" + RESET)
    print(WHITE + "Project   : USMAN ANONYMOUS HACKERS" + RESET)
    print(WHITE + "Version   : 2.0" + RESET)
    print(WHITE + "Developer : USMAN HANIF" + RESET)
    print(WHITE + "Country   : Pakistan" + RESET)
    print(GREEN + "\nMade for learning and responsible use." + RESET)

def main():
    while True:
        banner()
        print(GREEN + " [01] " + WHITE + "Public IP Information")
        print(GREEN + " [02] " + WHITE + "Phone Number Metadata")
        print(GREEN + " [03] " + WHITE + "DNS / Host Lookup")
        print(GREEN + " [04] " + WHITE + "Domain Connection Info")
        print(GREEN + " [05] " + WHITE + "Local Network Information")
        print(GREEN + " [06] " + WHITE + "About Developer")
        print(RED + " [00] " + WHITE + "Exit" + RESET)
        print(GREEN + "\n ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" + RESET)
        choice = input(YELLOW + " USMAN@ANONYMOUS-HACKERS >> " + RESET).strip()

        if choice == "1" or choice == "01":
            public_ip_info()
            pause()
        elif choice == "2" or choice == "02":
            phone_info()
            pause()
        elif choice == "3" or choice == "03":
            dns_lookup()
            pause()
        elif choice == "4" or choice == "04":
            domain_info()
            pause()
        elif choice == "5" or choice == "05":
            local_network_info()
            pause()
        elif choice == "6" or choice == "06":
            about()
            pause()
        elif choice in ("0", "00"):
            print(GREEN + "\nThanks for using USMAN ANONYMOUS HACKERS!" + RESET)
            break
        else:
            print(RED + "\nInvalid option. Please choose a menu number." + RESET)
            time.sleep(1)

if __name__ == "__main__":
    main()
