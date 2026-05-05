import cv2
import requests
import time

# --- CONFIGURATION ---
TOKEN = "YOU'RE_TOKEN_HERE"
CHANNEL_ID = "YOUR_CHANNEL_ID_HERE"
VIDEO_PATH = r"PATH_TO_BADAPPLE.MP4"

WIDTH = 75        
FPS_TARGET = 10    
ASCII_CHARS = "@%#*+=-:. "

def frame_to_ascii(frame, width=WIDTH):
    height, w = frame.shape[:2]
    new_height = int(width * (height / w) * 0.45)
    resized = cv2.resize(frame, (width, new_height))
    gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
    
    num_chars = len(ASCII_CHARS)
    lines = []
    for row in gray:
        line = "".join([ASCII_CHARS[int(pixel) * num_chars // 256] for pixel in row])
        lines.append(line)
    
    # On définit les balises de code sans utiliser de symboles bizarres directement
    balise = chr(96) * 3  # Ceci crée exactement ```
    corps = "\n".join(lines)
    
    return balise + "\n" + corps + "\n" + balise


def main():
    # --- ÉTAPE 1 : PRÉ-CALCUL ---
    print("--- Etape 1 : Pre-calcul des images ---")
    cap = cv2.VideoCapture(VIDEO_PATH)
    packets = [] 
    
    original_fps = cap.get(cv2.CAP_PROP_FPS)
    if original_fps == 0: original_fps = 30
    hop = max(1, round(original_fps / FPS_TARGET))

    frame_idx = 0
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret: break
        
        if frame_idx % hop == 0:
            packets.append(frame_to_ascii(frame))
        frame_idx += 1
    
    cap.release()
    print(f"Pret ! {len(packets)} images en memoire.")

    # --- ÉTAPE 2 : PRÉPARATION CONNEXION ---
    session = requests.Session()
    session.headers.update({"x-session-token": TOKEN, "Content-Type": "application/json"})
    base_url = "https://stoat.chat/api"

    print("Envoi du message initial...")
    try:
        res = session.post(f"{base_url}/channels/{CHANNEL_ID}/messages", 
                          json={"content": "Initialisation..."})
        message_id = res.json()['_id']
    except Exception as e:
        print(f"Erreur message initial : {e}")
        return

    # --- ÉTAPE 3 : DIFFUSION ---
    print(f"--- Diffusion a {FPS_TARGET} FPS ---")
    start_time = time.time()
    frame_duration = 1 / FPS_TARGET

    for i, frame_text in enumerate(packets):
        target_time = start_time + (i * frame_duration)
        
        # Rattrapage si on est trop lent
        if time.time() > target_time + (frame_duration * 2):
            continue

        try:
            # On utilise PATCH pour editer
            session.patch(f"{base_url}/channels/{CHANNEL_ID}/messages/{message_id}", 
                          json={"content": frame_text})
        except Exception as e:
            print(f"Loupe : {e}")

        # Attente précise
        wait_time = target_time - time.time()
        if wait_time > 0:
            time.sleep(wait_time)

if __name__ == "__main__":
    main()