import os, time, cv2, mss, numpy as np
from pynput import keyboard

region = {"top": 100, "left": 100, "width": 800, "height": 600}  
HZ = 20

held = set()
recording = False

def press(key):
    global recording
    if key == keyboard.Key.f8 and key not in held:   
        recording = not recording
        print("Recording..." if recording else "Stopped")
    held.add(key)

def release(key):
    held.discard(key)

keyboard.Listener(on_press=press, on_release=release).start()
KEYS = [keyboard.Key.up, keyboard.Key.down, keyboard.Key.left, keyboard.Key.right]

os.makedirs("laps", exist_ok=True)
frames, actions = [], []

with mss.mss() as sct:
    while True:
        start = time.perf_counter()

        img = np.array(sct.grab(region))
        img = cv2.cvtColor(img, cv2.COLOR_BGRA2GRAY)
        img = cv2.resize(img, (96, 96), interpolation=cv2.INTER_AREA)
        action = [k in held for k in KEYS]

        if recording:
            frames.append(img)
            actions.append(action)
        elif frames:                       
            name = f"laps/{time.time_ns()}.npz"
            np.savez_compressed(name, frames=np.array(frames), actions=np.array(actions))
            print(f"Saved {name} with {len(frames)} frames")
            frames, actions = [], []

        big = cv2.resize(img, (384, 384), interpolation=cv2.INTER_NEAREST)
        cv2.imshow("car view", big)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

        time.sleep(max(0, 1 / HZ - (time.perf_counter() - start)))

cv2.destroyAllWindows()