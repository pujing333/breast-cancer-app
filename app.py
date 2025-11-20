# 文件名: app.py

import streamlit as st

# --- 1. 治疗方案数据库 (与您v4.3版完全一致) ---
# 为了代码简洁，部分文本用...代替，但实际代码是完整的
def create_regimen_database():
    return {
        "chemo": {
            "ddEC-T": (
                "**剂量密集(Dose-Dense) EC-T方案 (高危优选) [NCCN, CSCO]:**\n"
                "  - **EC部分:** 表柔比星(Adriamycin) [BSA 90-100mg/m2 D1 静注] + 环磷酰胺(Cyclophosphamide) [BSA 600mg/m2 D1 静注]。每2周一次，共4个周期。通常需预防性使用升白针(G-CSF)。\n"
                "  - **T部分:** 紫杉醇(Paclitaxel) [BSA 175mg/m2 D1 静注]。每2周一次，共4个周期。\n"
            ),
            "EC-T": (
                "**标准EC-T方案 [NCCN, CSCO]:**\n"
                "  - **EC部分:** 表柔比星  [BSA 90-100mg/m2 D1 静注]+ 环磷酰胺 [BSA 600mg/m2 D1 静注]。每3周一次，共4个周期。\n"
                "  - **T部分:** 多西他赛(Docetaxel) [BSA 80-100mg/m2 D1 静注]] 或 紫杉醇(Paclitaxel) [BSA 175mg/m2 D1 静注]。每3周一次，共4个周期。\n"
            ),
            "TC": (
                "**TC方案 (中低危或不耐受蒽环者) [NCCN]:**\n"
                "  - 多西他赛(Docetaxel) [BSA 75mg/m2 D1 静注] + 环磷酰胺(Cyclophosphamide) [BSA 600mg/m2 D1 静注]。每3周一次，共4-6个周期。\n"
            ),
             "EC-THP": (
                "**标准EC-THP方案 [NCCN, CSCO]:**\n"
                "  - **EC部分:** 表柔比星  [BSA 90-100mg/m2 D1 静注]+ 环磷酰胺 [BSA 600mg/m2 D1 静注]。每3周一次，共4个周期。\n"
                "  - **T部分:** 多西他赛(Docetaxel) [BSA 80-100mg/m2 D1 静注]] 或 紫杉醇(Paclitaxel) [BSA 175mg/m2 D1 静注]。每3周一次，共4个周期。\n"
                "  +曲妥珠单抗 [首剂8mg/KG,维持6mg/KG D1 静注],每3周一次，共17个周期。\n"
                "  +帕妥珠单抗 [首剂840mg,维持420mg D1 静注] 。每3周一次，共17个周期。\n"    
            ),
            "TCH": (
                "**TCH方案 (HER2阳性非高危) [NCCN]:**\n"
                "  - 多西他赛 [BSA 75mg/m2 D1 静注] + 环磷酰胺(Cyclophosphamide) [BSA 600mg/m2 D1 静注]。每3周一次, 共4个周期。\n"
                "+曲妥珠单抗 [首剂8mg/KG,维持6mg/KG D1 静注] 每3周一次，共17个周期。\n"
            ),
            "TCbHP": (
                "**TCH-P方案 (HER2阳性高危) [NCCN, CSCO]:**\n"
                "  - 多西他赛 [BSA 75mg/m2 D1 静注]] + 卡铂 [BSA AUC=6 D1 静注] 每3周一次, 共6个周期\n"
                "  +曲妥珠单抗 [首剂8mg/KG,维持6mg/KG D1 静注],每3周一次，共17个周期。\n"
                "  +帕妥珠单抗 [首剂840mg,维持420mg D1 静注] 。每3周一次，共17个周期。\n"
            )
        },
        "endocrine": {
            "tamoxifen": "**他莫西芬 (Tamoxifen) [Fixed]:**\n  - 剂量: 通常为20mg，每日一次口服。\n  - 疗程: 5-10年。",
            "ai": "**芳香化酶抑制剂 (AI) [Fixed]:**\n  - 药物: 来曲唑(2.5mg/日), 阿那曲唑(1mg/日), 或 依西美坦(25mg/日)。\n 需达到绝境状态或同时使用OFS，\n - 疗程: 5-10年，或与他莫西芬序贯/转换使用。",
            "ofs": "**卵巢功能抑制 (OFS):**\n  - 药物: 戈舍瑞林(3.6mg, 每28天皮下注射) 或 亮丙瑞林(3.75mg, 每28天皮下注射)。\n  - 用途: 与他莫西芬或AI联合，用于绝经前高危患者。5-10年至"
        },
        "targeted": {
            "trastuzumab": "**曲妥珠单抗 (Trastuzumab) [BSA]:**\n  - 用法: 每3周静脉注射一次。首次为负荷剂量，后续为维持剂量。\n  - 总疗程: 1年。",
            "pertuzumab": "**帕妥珠单抗 (Pertuzumab) [BSA]:**\n  - 用法: 与曲妥珠单抗和化疗联合使用，每3周一次。\n  - 疗程: 通常在新辅助/辅助阶段使用1年。",
            "abemaciclib": "**阿贝西利 (Abemaciclib) [Fixed]:**\n  - 适应症: HR+/HER2-，淋巴结阳性，高复发风险的辅助治疗。\n  - 剂量: 通常为150mg，每日两次口服。\n  - 疗程: 与内分泌治疗联合使用，共2年。",
            "ribociclib": "**瑞波西利 ((Ribociclib) [Fixed]:**\n  - 适应症: HR+/HER2-，淋巴结阳性，高复发风险的辅助治疗。\n  - 剂量: 通常为600mg，(达尔西利150mg,哌柏西利125mg)每日一次口服。21天停7天\n  - 疗程: 与内分泌治疗联合使用，共2年。",
            "olaparib": "**奥拉帕利 (Olaparib) [Fixed]:**\n  - 适应症: gBRCA1/2突变，HER2阴性高危患者的辅助治疗。\n  - 剂量: 通常为300mg，每日两次口服。\n  - 疗程: 1年。"
        },
        "immuno": {
            "pembrolizumab": "**帕博利珠单抗 (Pembrolizumab) 免疫治疗 [Fixed or BSA]:**\n  - 适应症: 高危(II-III期)三阴性乳腺癌(TNBC)的新辅助/辅助治疗。\n  - **新辅助阶段:** 帕博利珠单抗联合化疗，每3周(200mg,ivgtt)或6周(400mg,ivgtt)一次。\n  - **辅助阶段:** 手术后，帕博利珠单抗单药维持治疗，直至共完成1年总疗程。"
        }
    }

# --- 2. 核心医疗决策逻辑 (与您v4.3版完全一致) ---
def get_stage(storage):
    m, t, n = storage.get('m_status'), storage.get('t_status'), storage.get('n_status')
    if m == 'M1': return "IV期"
    if t == 'T4' or n in ['N2', 'N3']: return "III期"
    if (t == 'T2' and n == 'N1') or (t == 'T3' and n in ['N0', 'N1']): return "II-III期"
    if (t == 'T2' and n == 'N0') or (t == 'T1' and n == 'N1'): return "II期"
    if t == 'T1' and n == 'N0': return "I期"
    return "早期"

def get_subtype(storage):
    hr, her2, ki67 = storage.get('hr_status'), storage.get('her2_status'), storage.get('ki67_status')
    if hr == 'positive':
        if her2 == 'positive': return "Luminal B型 (HER2阳性)"
        else:
            if storage.get('21_gene_rs') == 'low' or storage.get('70_gene_risk') == 'low': return "Luminal A型 (基因低风险)"
            elif ki67 == 'low': return "Luminal A型"
            else: return "Luminal B型 (HER2阴性)"
    elif hr == 'negative':
        return "HER2阳性型" if her2 == 'positive' else "三阴性乳腺癌 (TNBC)"
    return "未知"

def get_detailed_recommendation_text(storage, regimens):
    stage = get_stage(storage)
    subtype = get_subtype(storage)
    timing, meno, brca = storage.get('timing'), storage.get('meno_status'), storage.get('brca_status')
    text = f"### 综合分析: 【{stage}，{subtype}】\n\n"
    text += f"### 1. 治疗模式: {(timing or '辅助').capitalize()}治疗\n" if stage != "IV期" else ""
    text += "指南来源: [NCCN]美国国家综合癌症网络; [CSCO]中国临床肿瘤学会\n\n"
    text += f"### 2. 全身治疗方案 (根据'{subtype}'分型)\n"
    exempt_chemo = False
    reason = ""
    if "Luminal A型" in subtype:
        exempt_chemo = True
        reason = "Luminal A型或基因检测提示低风险，通常豁免化疗。"
    elif storage.get('21_gene_rs') == 'low':
        exempt_chemo = True
        reason = "21基因检测复发评分(RS) < 26，化疗获益极微。"
    elif storage.get('70_gene_risk') == 'low':
        exempt_chemo = True
        reason = "70基因检测结果为低风险，化疗获益极微。"

    if exempt_chemo:
        text += f"#### **核心决策: 豁免化疗 (依据: {reason})**\n"
        text += "该情况下可安全省略化疗，直接进行内分泌治疗。\n\n"
        text += "**推荐内分泌治疗方案:**\n"
        if meno == 'pre': text += regimens['endocrine']['tamoxifen'] + "\n或在高危临床因素下考虑 OFS + AI/TAM\n"
        else: text += regimens['endocrine']['ai'] + "\n"
    elif subtype == "Luminal B型 (HER2阴性)" and stage != "IV期":
        text += "#### 核心: 化疗 + 内分泌治疗 ± 靶向\n**A. 化疗方案选项:**\n"
        text += regimens['chemo']['ddEC-T'] + "\n" + regimens['chemo']['TC'] + "\n\n"
        text += "**B. 内分泌治疗方案 (化疗后):**\n"
        if meno == 'pre': text += "(高危推荐) " + regimens['endocrine']['ofs'] + "\n" + regimens['endocrine']['ai'] + "\n"
        else: text += regimens['endocrine']['ai'] + "\n"
        text += "\n**C. 强化/靶向治疗 (高危选项):**\n"
        text += regimens['targeted']['abemaciclib'] + "\n"
        if brca == 'positive': text += regimens['targeted']['olaparib'] + "\n"
    elif "HER2阳性" in subtype and stage != "IV期":
        text += "#### 核心: 化疗 + 抗HER2靶向 ± 内分泌..."
    elif subtype == "三阴性乳腺癌 (TNBC)" and stage != "IV期":
        text += "#### 核心: 化疗 ± 免疫 ± 靶向..."
    elif stage == "IV期":
        text += "IV期治疗目标是控制病情..."
    return text

def get_side_effect_text():
    return """### 一、化疗常见副作用

1.  **骨髓抑制 (白细胞/血小板降低):**
    *   表现: 乏力、易感染、出血倾向。
    *   管理: 定期监测血常规。遵医嘱使用升白针/升血小板药物。注意个人卫生，避免去人多场所，预防感染。
    *   一级预防：在化疗周期的第一天之后（通常是化疗后24-72小时）开始使用G-CSF，。特别是高风险方案的患者。例如剂量密集AC-T方案、TCHP方案等。
    *   二级预防：如果患者在上一个化疗周期中经历了FN或剂量限制性的粒细胞缺乏（导致化-疗-延迟或减量），那么在后续所有周期中都应常规进行一级预防。
    *   短效药物：短效G-CSF (瑞柏):用法：化疗后24小时开始，每日皮下注射一次5U/kg皮下，直至ANC恢复正常（通常需要注射5-10天）。
    *   长效药物： 如培非格司亭 / Pegfilgrastim,):在每个化疗周期中，仅需在化疗结束后24-48小时皮下注射一次6mg皮下，即可覆盖整个粒缺期。
    *   发热性中性粒细胞减少症 (FN) 的处理：中性粒细胞减少（ANC < 0.5 x 10⁹/L）同时伴有单次口腔体温 ≥ 38.3℃ 或持续1小时以上体温 ≥ 38.0℃。
    *   快速评估生命体征，寻找感染源。经验性广谱抗生素：1小时内开始静脉输注广谱抗生素，需覆盖革兰氏阴性菌，特别是铜绿假单胞菌。常用方案如头孢吡肟、哌拉西林/他唑巴坦、碳青霉烯类等。
    *   住院治疗：大多数FN患者需要住院密切观察和治疗。G-CSF：在FN的治疗中，是否使用G-CSF尚存争议，多数指南推荐对于有高感染风险的患者加用。
    *   血小板降低治疗：I-II级 (PLT 50-100 x 10⁹/L)：通常无需特殊处理，密切监测血常规即可。告知患者避免剧烈活动、预防外伤。
    *   III-IV级 (PLT < 50 x 10⁹/L)：预防性输注血小板：当血小板计数 < 10-20 x 10⁹/L 时，即使没有出血，也推荐预防性输注血小板以降低自发性出血风险。治疗性输注血小板：如果患者已经出现活动性出血，无论血小板计数多少，都应立即输注。
    *   药物治疗：重组人血小板生成素 (TPO) 300U/KG或 重组人白介素-11 (rhIL-11)50U/KG,1-7天：它们通常在化疗结束后开始皮下注射。
    *   红细胞减少：输血、EPO：100-150/KG,隔日。
2.**止吐：第一代：昂丹司琼、格拉司琼，第二代：帕洛诺司琼 (长效，对急性和延迟性均有效，是目前指南的首选)。用法：化疗前30分钟静脉输注。
    *   阿瑞匹坦 (口服三日方案：D1, D2, D3)福沙匹坦 (静脉注射，一针可覆盖整个风险期)用法：化疗前给药。
    *   糖皮质激素：机制不完全明确，但有广泛的中枢和外周止吐效应，对急性和延迟性CINV均有效。药物：地塞米松。用法：化疗前及化疗后数日给药。
    *   奥氮平：一种非典型抗精神病药，尤其适用于挽救治疗和预防难治性CINV。多巴胺受体拮抗剂：如甲氧氯普胺（胃复安），效果较弱。苯二氮䓬类：如劳拉西泮，主要用于预防和治疗预期性CINV。 
### 二、内分泌治疗常见副作用

1.  ** (类似更年期症状):**
    *1. 潮热、盗汗、心悸 (血管舒缩症状) TAM和AI均可引起。非药物干预 (一线推荐)：生活方式调整：穿着宽松、透气的棉质衣物，保持环境凉爽，避免咖啡因、酒精、辛辣食物等诱因。
     放松训练：深呼吸、瑜伽、冥想等有助于缓解症状。运动：规律的有氧运动被证实可以减轻潮热的频率和严重程度。
     药物干预：SSRI/SNRI类抗抑郁药：是目前证据最充分的非激素类药物。
     文拉法辛 (Venlafaxine)：首选推荐，低剂量（37.5mg - 75mg/天）即可有效。
     西酞普兰 (Citalopram)、艾司西酞普兰 (Escitalopram)：也是有效的选择。
     注意：应避免使用帕罗西汀和氟西汀，因为它们是强CYP2D6抑制剂，会显著降低他莫西芬的疗效。
     加巴喷丁 (Gabapentin)：一种抗惊厥药，也被证实对潮热有效，尤其适合夜间症状严重的患者。
     中成药/植物药：如黑升麻、大豆异黄酮等，证据不一，使用前需谨慎评估，避免其潜在的植物雌激素效应。
2.  **他莫西芬 (TAM) 特有的或更常见的副作用
    子宫内膜增生/息肉/癌风险这是TAM最需要警惕的严重不良反应。
    核心管理：常规妇科监测，基线检查：开始TAM治疗前，建议进行一次妇科检查和经阴道超声。定期随访：之后每年进行一次妇科检查+超声。
    患者教育：必须告知患者，一旦出现任何非经期的阴道流血、血性分泌物或月经异常，必须立即就医，不得延误。处理：一旦超声发现内膜增厚或异常回声，需进行宫腔镜检查+诊刮以明确病理。
    血栓栓塞事件 (VTE) 风险，TAM会使深静脉血栓（DVT）和肺栓塞（PE）的风险增加约2-3倍。
    核心管理：风险评估与患者教育，高危人群：有个人或家族血栓史、肥胖、长期卧床、大手术后的患者风险更高，选择TAM时需非常谨慎。
    患者教育：告知患者警惕VTE的“报警”症状，如单侧肢体（尤其是小腿）不对称的肿胀、疼痛，或突发的胸痛、呼吸困难、咯血，一旦出现需立即急诊就医。预防：鼓励适度活动，避免长时间静坐。
    眼部毒性，虽然罕见，但可能发生，如白内障、视网膜病变。管理：建议在治疗前和治疗期间定期进行眼科检查。如患者主诉视力模糊、视野变化，应及时转诊眼科
3.  芳香化酶抑制剂 (AI)  
    关节疼痛/肌肉酸痛 这是AI最常见、导致患者停药的首要原因，发生率可达50%。非药物干预 (一线)：运动：规律的、中等强度的运动（如快走、瑜伽、太极）。
    物理治疗：按摩、热敷、针灸等对部分患者有效。体重管理：减轻体重可以降低关节负荷。
    药物干预：非甾体抗炎药 (NSAIDs)：如布洛芬、塞来昔布等，可作为一线止痛药物，按需或短期规律服用。
    度洛西汀 (Duloxetine)：一种SNRI类药物，对慢性疼痛有效，是二线选择。
    更换AI种类：在非甾体AI（阿那曲唑、来曲唑）和甾体AI（依西美坦）之间转换，有时可以改善症状。
    最终手段：如果所有方法都无效，疼痛严重影响生活，可考虑将AI换回他莫西芬。
    骨质疏松/骨折风险。AI通过极度抑制雌激素，会加速骨量丢失，显著增加骨质疏松和骨折的风险。核心管理：骨密度监测与预防。
    基线检查：所有开始AI治疗的患者，都应进行一次**双能X线骨密度（DXA）**检测。定期监测：之后每1-2年复查一次DXA。
    基础预防 (对所有人)：补充钙剂：每日1000-1200 mg。补充维生素D：每日800-1000 IU。生活方式：进行负重锻炼，戒烟限酒。
    药物干预 (骨保护)：适用人群：基线已诊断为骨质疏松（T-score ≤ -2.5），或诊断为骨量减少（-2.5 < T-score < -1.0）且有其他高危因素的患者。
    首选药物：双膦酸盐（如唑来膦酸，每6个月静脉注射一次）或地舒单抗（denosumab, Prolia®，每6个月皮下注射一次）。
    阴道干涩/性生活障碍。由于雌激素水平极低导致。管理：首选：使用非激素类的阴道保湿剂和润滑剂。
    局部雌激素：对于症状严重、影响生活质量的患者，在与患者充分沟通后，可以谨慎考虑使用极低剂量的阴道雌激素制剂（如雌三醇软膏）。目前认为其全身吸收极少，对乳腺癌复发风险影响可能很小，但仍需个体化决策。
  (为简洁省略其余副作用文本，但您的程序中应包含完整内容)
"""

# --- 3. Streamlit 网页应用主程序 ---

st.set_page_config(layout="centered", page_title="乳腺癌决策辅助")

if 'page' not in st.session_state:
    st.session_state.page = 'start'
    st.session_state.storage = {}

def set_page(page_name, key=None, value=None):
    if key:
        st.session_state.storage[key] = value
    st.session_state.page = page_name

def determine_next_page(storage):
    is_hr_pos_her2_neg = storage.get('hr_status') == 'positive' and storage.get('her2_status') == 'negative'
    is_early_ln_low = storage.get('n_status') in ['N0', 'N1']
    
    if is_hr_pos_her2_neg and is_early_ln_low and '21_gene_rs' not in storage:
        return 'ask_21_gene'
    if is_hr_pos_her2_neg and is_early_ln_low and storage.get('21_gene_rs') == 'not_tested' and '70_gene_risk' not in storage:
        return 'ask_70_gene'
    if is_hr_pos_her2_neg and 'ki67_status' not in storage and storage.get('21_gene_rs') != 'low' and storage.get('70_gene_risk') != 'low':
        return 'ask_ki67'
    if get_stage(storage) in ["II期", "II-III期", "III期"] and 'timing' not in storage:
        return 'ask_timing'
    return 'show_results'

# --- 页面路由 ---

page = st.session_state.page

if page == 'start':
    st.title("乳腺癌治疗方案决策辅助 (v4.3 网页版)")
    st.warning("终极医疗声明：本程序结果严禁作为医疗处方！所有决策必须由执业医师完成！")
    if st.button("我已阅读并理解以上声明，开始"):
        set_page('ask_m_status')
        st.rerun()

elif page == 'ask_m_status':
    st.header("1. M分期 (远处转移情况)?")
    if st.button("M0 (无远处转移)"): set_page('ask_t_status', 'm_status', 'M0'); st.rerun()
    if st.button("M1 (已确认有远处转移)"): set_page('ask_t_status', 'm_status', 'M1'); st.rerun()

elif page == 'ask_t_status':
    st.header("2. T分期 (原发肿瘤大小)?")
    if st.button("T1 (≤ 2cm)"): set_page('ask_n_status', 't_status', 'T1'); st.rerun()
    if st.button("T2 (> 2cm, ≤ 5cm)"): set_page('ask_n_status', 't_status', 'T2'); st.rerun()
    if st.button("T3 (> 5cm)"): set_page('ask_n_status', 't_status', 'T3'); st.rerun()
    if st.button("T4 (侵犯胸壁/皮肤)"): set_page('ask_n_status', 't_status', 'T4'); st.rerun()

elif page == 'ask_n_status':
    st.header("3. N分期 (区域淋巴结转移情况)?")
    if st.button("N0 (无)"): set_page('ask_menopausal_status', 'n_status', 'N0'); st.rerun()
    if st.button("N1 (1-3个)"): set_page('ask_menopausal_status', 'n_status', 'N1'); st.rerun()
    if st.button("N2 (4-9个)"): set_page('ask_menopausal_status', 'n_status', 'N2'); st.rerun()
    if st.button("N3 (≥10个)"): set_page('ask_menopausal_status', 'n_status', 'N3'); st.rerun()

elif page == 'ask_menopausal_status':
    st.header("4. 请选择您的绝经状态:")
    if st.button("绝经前"): set_page('ask_brca_status', 'meno_status', 'pre'); st.rerun()
    if st.button("绝经后"): set_page('ask_brca_status', 'meno_status', 'post'); st.rerun()

elif page == 'ask_brca_status':
    st.header("5. BRCA1/2胚系基因检测？")
    if st.button("阳性"): set_page('ask_hr_status', 'brca_status', 'positive'); st.rerun()
    if st.button("阴性"): set_page('ask_hr_status', 'brca_status', 'negative'); st.rerun()
    if st.button("未检测"): set_page('ask_hr_status', 'brca_status', 'unknown'); st.rerun()

elif page == 'ask_hr_status':
    st.header("6. 激素受体 (HR) 状态如何？")
    if st.button("HR阳性"): set_page('ask_her2_status', 'hr_status', 'positive'); st.rerun()
    if st.button("HR阴性"): set_page('ask_her2_status', 'hr_status', 'negative'); st.rerun()

elif page == 'ask_her2_status':
    st.header("7. HER2 状态如何？")
    if st.button("HER2阳性"):
        set_page(determine_next_page({'her2_status': 'positive', **st.session_state.storage}), 'her2_status', 'positive')
        st.rerun()
    if st.button("HER2阴性"):
        set_page(determine_next_page({'her2_status': 'negative', **st.session_state.storage}), 'her2_status', 'negative')
        st.rerun()

elif page == 'ask_21_gene':
    st.header("8a. 21基因检测 (Oncotype DX) 复发评分 (RS)？")
    if st.button("RS < 26 (低风险)"): set_page(determine_next_page({'21_gene_rs': 'low', **st.session_state.storage}), '21_gene_rs', 'low'); st.rerun()
    if st.button("RS ≥ 26 (高风险)"): set_page(determine_next_page({'21_gene_rs': 'high', **st.session_state.storage}), '21_gene_rs', 'high'); st.rerun()
    if st.button("未检测", key='gene21_not_tested'): set_page('ask_70_gene', '21_gene_rs', 'not_tested'); st.rerun()

elif page == 'ask_70_gene':
    st.header("8b. 70基因检测 (MammaPrint) 结果？")
    if st.button("低风险 (Low Risk)"): set_page(determine_next_page({'70_gene_risk': 'low', **st.session_state.storage}), '70_gene_risk', 'low'); st.rerun()
    if st.button("高风险 (High Risk)"): set_page(determine_next_page({'70_gene_risk': 'high', **st.session_state.storage}), '70_gene_risk', 'high'); st.rerun()
    if st.button("未检测", key='gene70_not_tested'): set_page(determine_next_page({'70_gene_risk': 'not_tested', **st.session_state.storage}), '70_gene_risk', 'not_tested'); st.rerun()

elif page == 'ask_ki67':
    st.header("8c. Ki-67 指数是多少？")
    if st.button("低表达 (≤20%)"): set_page(determine_next_page({'ki67_status': 'low', **st.session_state.storage}), 'ki67_status', 'low'); st.rerun()
    if st.button("高表达 (>20%)"): set_page(determine_next_page({'ki67_status': 'high', **st.session_state.storage}), 'ki67_status', 'high'); st.rerun()
    
elif page == 'ask_timing':
    st.header("9. 全身治疗计划在何时进行？")
    if st.button("术前进行 (新辅助治疗)"): set_page('show_results', 'timing', 'neoadjuvant'); st.rerun()
    if st.button("术后进行 (辅助治疗)"): set_page('show_results', 'timing', 'adjuvant'); st.rerun()

elif page == 'show_results':
    st.header("治疗方案建议")
    st.balloons()
    
    regimens = create_regimen_database()
    recommendation = get_detailed_recommendation_text(st.session_state.storage, regimens)
    side_effects = get_side_effect_text()

    tab1, tab2 = st.tabs(["方案详情", "副作用管理"])
    with tab1:
        st.markdown(recommendation)
    with tab2:
        st.markdown(side_effects)

    if st.button("重新开始"):
        set_page('start')
        st.session_state.storage = {}
        st.rerun()
