
import time

def typing_tracker():
    print("⌨️ Typing Tracker (Safe Keylogger Demo)")
    print("Type below and press ENTER:\n")
    start = time.time()
    try:
        typed = input("Your input: ")
    except KeyboardInterrupt:
        print("\nCancelled.")
        return
    duration = time.time() - start
    speed = (len(typed) / duration) if duration > 0 else 0.0
    with open("typing_log.txt", "a", encoding="utf-8") as f:
        f.write(f"Typed: {typed} | Chars: {len(typed)} | Time: {duration:.2f}s | Speed: {speed:.2f} chars/s\n")
    print("\n✅ Logged to typing_log.txt")
    print(f"⏱️ {len(typed)} chars in {duration:.2f}s → {speed:.2f} chars/s")

if __name__ == "__main__":
    typing_tracker()
