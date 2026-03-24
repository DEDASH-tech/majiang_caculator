import streamlit as st
from decimal import Decimal, ROUND_HALF_UP

def calculate_split(scores, m_val):
    total_score = sum(scores.values())
    total_cents = int((Decimal(str(m_val)) * 100).quantize(Decimal('1'), rounding=ROUND_HALF_UP))

    if total_score == 0:
        base_cent = total_cents // 4
        rem = total_cents % 4
        cents = {k: base_cent for k in ['A', 'B', 'C', 'D']}
        for i, k in enumerate(['A', 'B', 'C', 'D']):
            if i < rem:
                cents[k] += 1
    else:
        cents = {}
        for name in ['A', 'B', 'C', 'D']:
            exact_cents = (Decimal(total_cents) * Decimal(scores[name])) / Decimal(total_score)
            cents[name] = int(exact_cents.quantize(Decimal('1'), rounding=ROUND_HALF_UP))

        current_total_cents = sum(cents.values())
        diff = total_cents - current_total_cents

        if diff > 0:
            sorted_names = sorted(cents.keys(), key=lambda k: (-scores[k], k))
            for i in range(diff):
                cents[sorted_names[i]] += 1
        elif diff < 0:
            sorted_names = sorted(cents.keys(), key=lambda k: (scores[k], k))
            for i in range(abs(diff)):
                cents[sorted_names[i]] -= 1

    return {k: v / 100 for k, v in cents.items()}

# --- 网页界面部分 ---
st.title("💸 精确账单分摊计算器")
st.write("根据分数占比分配金额，保证总和绝对精确，且分数高者优先承担四舍五入的余数。")

# 使用分列排版让界面更好看
col1, col2 = st.columns(2)
with col1:
    a = st.number_input("A 的分数", min_value=0, value=50)
    b = st.number_input("B 的分数", min_value=0, value=0)
with col2:
    c = st.number_input("C 的分数", min_value=0, value=30)
    d = st.number_input("D 的分数", min_value=0, value=0)

m = st.number_input("总金额 (元)", min_value=0.00, value=30.00, step=1.00)

if st.button("开始计算", type="primary"):
    scores = {'A': a, 'B': b, 'C': c, 'D': d}
    results = calculate_split(scores, m)
    
    st.subheader("最终付款方案")
    # 展示结果
    res_col1, res_col2, res_col3, res_col4 = st.columns(4)
    res_col1.metric(label="A 需要付", value=f"{results['A']:.2f} 元")
    res_col2.metric(label="B 需要付", value=f"{results['B']:.2f} 元")
    res_col3.metric(label="C 需要付", value=f"{results['C']:.2f} 元")
    res_col4.metric(label="D 需要付", value=f"{results['D']:.2f} 元")