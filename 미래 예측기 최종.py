import tkinter as tk
import random
from datetime import datetime

# 행동 단어
verbs = [
    "새벽 12시 넘어 자", "라면 먹", "게임하", "폰 붙잡", "싸우", "바닥에 눕",
    "과자 먹", "문 갑자기 열", "공부 미루", "멍 때리",
    "불 끄고 돌아다니", "창문 열", "너무 크게 말하", "지하 탐험가"
]

# 이유 리스트
reasons = [
    "이상하게 오늘은 느낌이 안 좋다.",
    "내가 이건 진짜 하지 말랬다.",
    "사고 난다.",
    "나중에 너가 후회한다.",
    "진짜 오늘만 참아라."
]

# 공포 단어 모드용 단어 (선택적)
horror_words = [
    "귀신", "소름", "어둠", "비명", "그림자", "창백한 얼굴", "흉터", "이상한 소리","이상한 사람"
]

last_used_date = None  # 하루 1회 체크용

def generate_message():
    global last_used_date
    today = datetime.now().date()

    # 하루 1회 제한 ON & 오늘 이미 사용했으면 종료
    if limit_var.get() == 1 and last_used_date == today:
        label.config(text="오늘은 이미 발신 메시지를 받았습니다. 내일 다시 수신 받아보세요.")
        return

    verb = random.choice(verbs)
    reason = random.choice(reasons)

    # 공포 단어 모드가 켜져있으면 랜덤 공포 단어 추가
    if horror_var.get() == 1:
        reason += " " + random.choice(horror_words)

    msg = f"오늘 {verb}지 마. {reason}"
    label.config(text=msg)
    last_used_date = today

# 자동 클릭 기능
def auto_click():
    if auto_var.get() == 1:
        generate_message()
        root.after(5000, auto_click)  # 4초마다 자동 클릭

# 옵션창 접기/펼치기
def toggle_options():
    if options_frame.winfo_ismapped():
        options_frame.pack_forget()
    else:
        options_frame.pack(side="bottom", fill="x", padx=10, pady=5)

root = tk.Tk()
root.title("오늘 OO 하지 마")
root.geometry("600x280")
root.resizable(True, True)

# 메시지 라벨
label = tk.Label(root, text="버튼을 눌러 오늘 하지 말아야 할 행동을 수신 받아보세요.",
                 font=("맑은 고딕", 14), wraplength=580, justify="left")
label.pack(pady=20, padx=10, fill="both")

# 생성 버튼
button = tk.Button(root, text="메시지 생성", font=("맑은 고딕", 14), command=generate_message)
button.pack(side="bottom", pady=10)

# 옵션창 프레임 (햄버거 버튼으로 접기/펼치기)
options_frame = tk.Frame(root)
options_frame.pack(side="bottom", fill="x", padx=10, pady=5)

# 공포 단어 모드 체크박스
horror_var = tk.IntVar(value=0)
horror_check = tk.Checkbutton(options_frame, text="공포 모드", variable=horror_var)
horror_check.pack(anchor="w")

# 자동 클릭 체크박스
auto_var = tk.IntVar(value=0)
auto_check = tk.Checkbutton(options_frame, text="자동 클릭", variable=auto_var, command=auto_click)
auto_check.pack(anchor="w")

# 하루 1회 제한 체크박스
limit_var = tk.IntVar(value=0)
limit_check = tk.Checkbutton(options_frame, text="하루 1회", variable=limit_var)
limit_check.pack(anchor="w")

root.mainloop()
