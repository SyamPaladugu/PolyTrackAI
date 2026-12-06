import time, cv2, mss, numpy as np

region = {"top": 100, "left": 100, "width": 800, "height": 600}  # change to fit your game
HZ = 20

with mss.mss() as sct:
    while True:
        start = time.perf_counter()

        img = np.array(sct.grab(region))                 # screenshot
        img = cv2.cvtColor(img, cv2.COLOR_BGRA2GRAY)     # color -> gray
        img = cv2.resize(img, (96, 96), interpolation=cv2.INTER_AREA)

        big = cv2.resize(img, (384, 384), interpolation=cv2.INTER_NEAREST)
        cv2.imshow("car view", big)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

        time.sleep(max(0, 1 / HZ - (time.perf_counter() - start)))
        print(f"FPS: {1 / (time.perf_counter() - start):.1f}")

cv2.destroyAllWindows()