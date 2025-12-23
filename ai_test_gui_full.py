import tkinter as tk
from tkinter import scrolledtext
from tkinter import PhotoImage

# --------------------------------------
# 테스트 문항 데이터
# --------------------------------------
tests = {
    "연애 궁합 테스트": [
        ("상대의 연락 텀이 길면?", ["불안하다", "그럴 수도 있지", "오히려 편함"]),
        ("데이트 약속이 취소되면?", ["실망한다", "이해하려 함", "오히려 좋음"]),
        ("먼저 표현하는 편?", ["항상 그렇다", "가끔 한다", "거의 안 한다"]),
        ("질투심은?", ["많다", "보통이다", "거의 없다"]),
        ("연애할 때 가장 중요한 건?", ["소통", "배려", "자유"]),
        ("갈등이 생기면?", ["바로 해결하려 함", "시간 두고 풀기", "회피 후 천천히"]),
        ("서로 바쁜 기간이면?", ["불안하다", "기다린다", "그냥 내 할 일 함"]),
        ("스킨십 스타일?", ["주도적", "적당히", "소극적"]),
    ],
    "성향 유형 테스트": [
        ("새로운 사람과 만나면?", ["에너지 얻음", "보통", "피곤함"]),
        ("예상 밖 일정 변경?", ["즐거움", "괜찮음", "스트레스"]),
        ("문제 생기면?", ["즉시 해결", "의견 물음", "혼자 생각"]),
        ("계획 스타일?", ["정확히 세움", "대략 정함", "즉흥"]),
        ("감정 표현?", ["직설적", "필요할 때만", "어지간하면 말 안 함"]),
        ("집중력 타입?", ["몰입 강함", "보통", "금방 흐트러짐"]),
        ("새 환경 적응?", ["빠름", "보통", "느림"]),
        ("사람들 속 위치?", ["중심", "중간", "구석"]),
    ],
    "사교성 테스트": [
        ("모임에서 나는?", ["중심", "중간", "구석"]),
        ("먼저 말 걸기?", ["내가 먼저", "상황 따라", "상대가 먼저"]),
        ("새로운 환경?", ["재밌음", "괜찮음", "불편함"]),
        ("대화 주도?", ["자연스럽게 함", "상대 따라감", "거의 안 함"]),
        ("갑작스러운 약속?", ["좋아함", "애매함", "거절하고 싶음"]),
        ("혼자 있는 시간?", ["지루함", "괜찮음", "필수임"]),
        ("낯선 사람?", ["금방 친해짐", "상대에 따라", "어려움"]),
        ("무리 활동?", ["좋아함", "가끔", "잘 안 함"]),
    ]
}

# --------------------------------------
# 결과 생성
# --------------------------------------
def generate_result_text():
    result_lines = [
        "여러 선택 속에서 나타난 흐름을 보면 당신은 상황을 균형 있게 바라보는 편이에요.",
        "감정이나 관계에서도 한쪽으로 치우치지 않고 조절 능력이 돋보입니다.",
        "상대의 분위기를 자연스럽게 읽는 장점 덕분에 관계를 부드럽게 이어갈 가능성이 커요.",
        "또한 스스로의 페이스를 유지하면서도 배려를 잃지 않아 안정적인 인상을 줍니다.",
        "이런 성향은 조용하지만 진심 있는 사람과 함께할 때 특별히 좋은 조화를 이루게 해요."
    ]
    return "\n".join(result_lines)

# --------------------------------------
# GUI 시작
# --------------------------------------
root = tk.Tk()
root.title("AI 성향 분석 테스트")
root.geometry("900x650")
root.config(bg="#FFE4EC")

current_test = None
current_q = 0
answers = []

# --------------------------------------
# 시작 화면
# --------------------------------------
title = tk.Label(root, text="AI 성향 분석 테스트", font=("Arial", 32, "bold"), bg="#FFE4EC", fg="#FF1493")
title.pack(pady=40)

# 구석 이미지
try:
    corner_img = PhotoImage(file="다운로드-Photoroom.png")
    img_label = tk.Label(root, image=corner_img, bg="#FFE4EC")
    img_label.place(x=1000, y=10)  # 오른쪽 상단 구석 위치
except Exception as e:
    print("이미지 불러오기 실패:", e)

select_label = tk.Label(root, text="원하는 테스트를 선택하세요", font=("Arial", 22), bg="#FFE4EC")
select_label.pack(pady=10)

test_btn_frame = tk.Frame(root, bg="#FFE4EC")
test_btn_frame.pack(pady=20)

def start_test(name):
    global current_test, current_q, answers
    current_test = name
    current_q = 0
    answers = []

    title.pack_forget()
    select_label.pack_forget()
    test_btn_frame.pack_forget()
    if 'img_label' in globals():
        img_label.place_forget()

    show_question()

for name in tests.keys():
    tk.Button(
        test_btn_frame,
        text=name,
        font=("Arial", 20),
        width=22, height=2,
        bg="#FFB6C1",
        fg="white",
        command=lambda n=name: start_test(n)
    ).pack(pady=12)

# --------------------------------------
# 질문 화면
# --------------------------------------
q_label = tk.Label(root, font=("Arial", 24, "bold"), bg="#FFE4EC", wraplength=820)
answer_btn_frame = tk.Frame(root, bg="#FFE4EC")

def select_answer(index):
    global current_q
    answers.append(index)

    current_q += 1
    if current_q >= len(tests[current_test]):
        show_result()
    else:
        show_question()

def show_question():
    q_label.pack(pady=40)
    answer_btn_frame.pack(pady=20)

    for w in answer_btn_frame.winfo_children():
        w.destroy()

    question, options = tests[current_test][current_q]
    q_label.config(text=f"Q{current_q+1}. {question}")

    for i, text in enumerate(options):
        tk.Button(
            answer_btn_frame,
            text=text,
            width=32,
            height=2,
            font=("Arial", 18),
            bg="#FF91A4",
            fg="white",
            command=lambda i=i: select_answer(i)
        ).pack(pady=12)

# --------------------------------------
# 결과 화면
# --------------------------------------
def show_result():
    result_win = tk.Toplevel(root)
    result_win.title("결과 분석")
    result_win.geometry("750x550")
    result_win.config(bg="#FFF0F5")

    tk.Label(
        result_win, text="AI 분석 결과",
        font=("Arial", 30, "bold"),
        bg="#FFF0F5", fg="#FF1493"
    ).pack(pady=25)

    text_box = scrolledtext.ScrolledText(
        result_win, width=70, height=12,
        font=("Arial", 15)
    )
    text_box.pack(pady=20)
    text_box.insert(tk.END, generate_result_text())
    text_box.config(state="disabled")

    tk.Button(
        result_win, text="닫기",
        font=("Arial", 18),
        width=12, height=1,
        bg="#FF69B4", fg="white",
        command=result_win.destroy
    ).pack(pady=10)

root.mainloop()