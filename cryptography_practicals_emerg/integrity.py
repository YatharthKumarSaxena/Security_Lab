import hashlib
import hmac

def integrity_menu():
    message = input("Enter message: ")
    digest = hashlib.sha256(message.encode("utf-8")).hexdigest()
    print("SHA-256 digest:", digest)
    changed = input("Enter received message to verify (press Enter to use original): ")
    if changed == "":
        changed = message
    received_digest = hashlib.sha256(changed.encode("utf-8")).hexdigest()
    print("Received digest:", received_digest)
    print("Integrity:", "INTACT" if digest == received_digest else "MESSAGE MODIFIED")
    if input("Do you also want to demonstrate HMAC? (y/n): ").strip().lower() == "y":
        key = input("Enter shared secret key: ").encode("utf-8")
        tag = hmac.new(key, message.encode("utf-8"), hashlib.sha256).hexdigest()
        print("HMAC-SHA256:", tag)
        check = hmac.new(key, changed.encode("utf-8"), hashlib.sha256).hexdigest()
        print("MAC verification:", "AUTHENTIC" if hmac.compare_digest(tag, check) else "INVALID")
