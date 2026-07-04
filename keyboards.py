from telegram import ReplyKeyboardMarkup

# القائمة الرئيسية
main_keyboard = ReplyKeyboardMarkup(
    [
        ["🌿 سبحان الله وبحمده"],
        ["🌳 سبحان الله والحمد لله ولا إله إلا الله والله أكبر"],
        ["🤍 أستغفر الله"],
        ["💎 لا حول ولا قوة إلا بالله"],
        ["📊 إحصائياتي", "🌴 بشائر الجنة"],
        ["📚 الأدلة النبوية", "⚙️ الإعدادات"]
    ],
    resize_keyboard=True
)

# قائمة الأدلة النبوية
hadith_keyboard = ReplyKeyboardMarkup(
    [
        ["🌿 سبحان الله وبحمده"],
        ["🔙 رجوع"]
    ],
    resize_keyboard=True
)