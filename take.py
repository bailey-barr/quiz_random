import csv
import random
import os

def load_and_filter_quiz(csv_file, target_subject):
    filtered_questions = []
    if not os.path.exists(csv_file):
        print(f"錯誤：找不到題庫檔案 '{csv_file}'")
        return filtered_questions
    with open(csv_file, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get('subject', '').strip() == target_subject.strip():
                filtered_questions.append(row)
    return filtered_questions

def draw_questions(questions, count=5):
    if len(questions) < count:
        print(f"提示：該科目題庫僅有 {len(questions)} 題，將全部列出。")
        count = len(questions)
    return random.sample(questions, count)

def display_quiz(selected_questions):
    for idx, q in enumerate(selected_questions, 1):
        q_type = "【複選題】" if q.get('is_multiple') == '1' else "【單選題】"
        print(f"### 第 {idx} 題 {q_type} (科目：{q.get('subject')})")
        print(f"* **題目**：{q['question']}")
        print(f"* **選項**：\n  ① {q['op1']}\n  ② {q['op2']}\n  ③ {q['op3']}\n  ④ {q['op4']}")
        print(f"* **答案**：{q['ans']}\n" + "-"*50)

if __name__ == "__main__":
    csv_path = "my_bank.csv"
    print("=== 歡迎使用單一科目抽題系統 ===")
    input_sub = input("請輸入欲抽取的科目名稱：")
    quiz_pool = load_and_filter_quiz(csv_path, input_sub)
    if not quiz_pool:
        print(f"\n抱歉，找不到科目為 [{input_sub}] 的題目。")
    else:
        print(f"\n成功！在該科目中找到 {len(quiz_pool)} 題。")
        drawn_q = draw_questions(quiz_pool, count=5)
        print(f"=== 隨機抽出 {len(drawn_q)} 題結果如下 ===\n")
        display_quiz(drawn_q)
