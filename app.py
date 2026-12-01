import streamlit as st

NAME = "كاظم جودة الجبوري"
UNIVERSITY = "جامعة الفرات الأوسط التقنية"
DEPARTMENT = "قسم برمجيات وذكاء اصطناعي"
SECTION = "المرحلة الأولى | الشعبة 5"

knowledge = {
    ("هلا", "مرحبا", "السلام عليكم", "سلام", "اهلا", "صباح الخير", "مساء الخير"): (
        "أهلاً بك يا صديقي! نورت المساعد. شلونك اليوم؟ شنو تحب نراجع أو نسولف بيه؟"
    ),
    ("شلونك", "كيف حالك", "شخبارك", "اخبارك", "عامل ايه"): (
        "الحمد لله بخير وجاهز أساعدك بكل وقت! أنت شلونك وشلون دراستك اليوم؟"
    ),
    ("منو انت", "من انت", "شنو انت", "تعريف"): (
        f"أنا مساعدك الدراسي والشخصي، مصمم لطلاب {DEPARTMENT} ({SECTION}) في {UNIVERSITY}، وبرمجة وتطوير {NAME}."
    ),
    ("شكرا", "مشكور", "تسلم", "عاشت ايدك", "رحم الله والديك"): (
        "تدلل بالخدمة دائماً! إذا احتجت أي شيء بالدراسة أو غيرها أنا موجود."
    ),
    ("باي", "مع السلامة", "تصبح على خير", "اروح"): (
        "في أمان الله! لا تنسى ترتاح وتراجع زين، ونكمل بأي وقت ترجع بيه."
    ),
    ("تعبان", "مليت", "نعسان", "ضايج", "صعب", "خايف"): (
        "حقك ترتاح شوية إذا تعبت! خذ بريك 5 أو 10 دقائق واشرب مي، وبعدها نرجع خطوة خطوة بدون ضغط."
    ),
    ("محاضرات", "محاضرة", "جدول"): (
        "📅 **جدول المحاضرات:** معلن في لوحة إعلانات القسم أو القناة الرسمية للشعبة 5."
    ),
    ("امتحان", "امتحانات", "اختبار", "كويز", "سعي"): (
        "📝 **الامتحانات:** مواعيد الامتحانات الفصلية والنهائية تعلنها اللجنة الامتحانية في القسم."
    ),
    ("رياضيات", "ماث", "math", "مصفوفات", "تفاضل", "تكامل", "دوال"): (
        "📐 **مادة الرياضيات (المرحلة الأولى):**\n"
        "- **المواضيع الأساسية:** الدوال، الغايات والاستمرارية، التفاضل، التكامل، والمصفوفات والمتجهات.\n"
        "- **نصيحة للدراسة:** ركّز على حل الأمثلة المحلولة بيدك لأنها الأساس."
    ),
    ("مبادئ الذكاء الاصطناعي", "مبادئ الذكاء", "ذكاء اصطناعي", "ذكاء", "ai", "وكيل"): (
        "🤖 **مبادئ الذكاء الاصطناعي:**\n"
        "- **التعريف:** فرع من علوم الحاسوب يهدف لبناء أنظمة تحاكي القدرات الذهنية البشرية مثل التعلم والاستنتاج وحل المشكلات.\n"
        "- **المواضيع الأساسية:** الوكلاء الأذكياء (Intelligent Agents)، فضاء البحث، وخوارزميات البحث (BFS, DFS, A*)."
    ),
    ("c++", "سي بلس بلس", "برمجة", "كود", "متغيرات", "حلقات", "مصفوفة"): (
        "💻 **لغة C++:**\n"
        "- **الهيكل الأساسي:** `#include <iostream>` و `int main()`.\n"
        "- **المواضيع الأساسية:** أنواع البيانات، `cin` و `cout`، الجمل الشرطية، الحلقات التكرارية، الدوال، والمصفوفات."
    ),
    ("حقوق الانسان", "حقوق", "حريات", "الاعلان العالمي"): (
        "⚖️ **مادة حقوق الإنسان:**\n"
        "- **المفهوم:** الحقوق والحريات الأساسية لكل إنسان دون تمييز.\n"
        "- **أبرز المحاور:** الإعلان العالمي لحقوق الإنسان، العهدان الدوليان، وأجيال حقوق الإنسان الثلاثة."
    ),
    ("عربي", "لغة عربية", "قواعد", "همزة", "نحو", "املاء"): (
        "📖 **اللغة العربية:**\n"
        "- **أبرز المحاور:** قواعد الإملاء والهمزات، الجملة الاسمية والفعلية، وعلامات الترقيم والكتابة الرسمية."
    ),
}

def normalize_text(text: str) -> str:
    text = text.lower().strip()
    replacements = {
        "أ": "ا", "إ": "ا", "آ": "ا",
        "ى": "ي", "ة": "ه", "ؤ": "و", "ئ": "ي"
    }
    for src, dst in replacements.items():
        text = text.replace(src, dst)
    return text

def extract_user_name(question: str) -> str | None:
    q = question.strip()
    for prefix in ["اسمي ", "انا ", "اني "]:
        if q.startswith(prefix):
            name_part = q[len(prefix):].strip()
            if name_part and len(name_part.split()) <= 3:
                return name_part
    return None

def reply(question: str) -> str:
    detected_name = extract_user_name(question)
    if detected_name:
        st.session_state.user_name = detected_name
        return f"أهلاً بك يا {detected_name}! تشرفت بمعرفتك، شلون أقدر أساعدك اليوم؟"

    q = normalize_text(question)
    for keywords, answer in knowledge.items():
        for kw in keywords:
            if normalize_text(kw) in q:
                if st.session_state.user_name and kw in ["هلا", "مرحبا", "السلام عليكم", "سلام", "اهلا", "شلونك", "شخبارك"]:
                    return f"أهلاً يا {st.session_state.user_name}! {answer}"
                return answer

    prefix_name = f"يا {st.session_state.user_name}، " if st.session_state.user_name else ""
    return (
        f"عذراً {prefix_name}ما عندي جواب مباشر لهذا السؤال. تحب نسولف أو نسأل عن إحدى المواد:\n"
        "**الرياضيات، مبادئ الذكاء الاصطناعي، لغة C++، حقوق الإنسان، اللغة العربية.**"
    )

st.set_page_config(page_title=f"مساعد {NAME}", page_icon="🎓")
st.title(f"🎓 مساعد {NAME}")
st.caption(f"{UNIVERSITY} | {DEPARTMENT}")
st.caption(f"{SECTION} | برمجة وتطوير: {NAME}")

if "user_name" not in st.session_state:
    st.session_state.user_name = None

if "messages" not in st.session_state:
    st.session_state.messages = [
        ("assistant", "هلا بيك! أنا مساعدك الشخصي والدراسي. كلي اسمك حتى أناديك بيه، أو اسألني عن أي مادة أو سولف وياي.")
    ]

with st.sidebar:
    st.header("📚 مواد المرحلة الأولى")
    if st.session_state.user_name:
        st.success(f"المستخدم الحالي: {st.session_state.user_name}")
    if st.button("📐 الرياضيات"):
        st.info(reply("رياضيات"))
    if st.button("🤖 مبادئ الذكاء الاصطناعي"):
        st.info(reply("مبادئ الذكاء الاصطناعي"))
    if st.button("💻 لغة C++"):
        st.info(reply("c++"))
    if st.button("⚖️ حقوق الإنسان"):
        st.info(reply("حقوق الانسان"))
    if st.button("📖 اللغة العربية"):
        st.info(reply("عربي"))
    st.divider()
    if st.button("🗑️ مسح المحادثة"):
        st.session_state.messages = [
            ("assistant", "بدينا محادثة جديدة! شلون أقدر أساعدك هسه؟")
        ]
        st.rerun()

question = st.chat_input("اكتب سؤالك أو سولف هنا...")
if question:
    st.session_state.messages.append(("user", question))
    st.session_state.messages.append(("assistant", reply(question)))

for role, text in st.session_state.messages:
    st.chat_message(role).write(text)
