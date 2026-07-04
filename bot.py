from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

from config import TOKEN
from database import (
    create_tables,
    add_user,
    increase_dhikr,
    get_dhikr_count,
    get_all_counts,
)
from keyboards import main_keyboard
from dhikr_data import DHIKR


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user = update.effective_user

    add_user(
        user.id,
        user.first_name,
        user.username
    )

    await update.message.reply_text(
        "🌿 دفتر الطاعات\n\n"
        "اختر الذكر الذي تريد تسجيله:",
        reply_markup=main_keyboard
    )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text
    user_id = update.effective_user.id

    # ==========================
    # 📊 الإحصائيات
    # ==========================
    if text == "📊 إحصائياتي":

        counts = get_all_counts(user_id)

        if not counts:
            await update.message.reply_text("لم تسجل أي ذكر بعد 🌿")
            return

        message = "📊 إحصائياتك\n\n"

        total = 0

        for key, count in counts:

            total += count

            for button, data in DHIKR.items():
                if data["key"] == key:
                    message += f"{button}: {count}\n"

        message += f"\n━━━━━━━━━━━━\n\n✨ مجموع الأذكار: {total}"

        await update.message.reply_text(message)
        return

    # ==========================
    # 🌴 بشائر الجنة
    # ==========================
    if text == "🌴 بشائر الجنة":

        counts = get_all_counts(user_id)
        print("COUNTS =", counts)
        print("DHIKR =", DHIKR)

        palms = 0
        trees = 0
        palaces = 0

        for key, count in counts:

            for data in DHIKR.values():

                if data["key"] == key:

                    palms += data["paradise"]["palms"] * count
                    trees += data["paradise"]["trees"] * count
                    palaces += data["paradise"]["palaces"] * count

        message = (
            "🌴 بشائر الجنة\n\n"
            f"🌴 النخلات: {palms}\n"
            f"🌳 الأشجار: {trees}\n"
            f"🏰 القصور: {palaces}"
        )

        await update.message.reply_text(message)
        return

    # ==========================
    # الأذكار
    # ==========================
    if text not in DHIKR:
        return

    dhikr = DHIKR[text]

    increase_dhikr(user_id, dhikr["key"])

    count = get_dhikr_count(user_id, dhikr["key"])

    await update.message.reply_text(
        f"✅ تم التسجيل\n\n"
        f"{dhikr['reward']}\n\n"
        f"📊 عددك: {count}"
    )


create_tables()

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, buttons))

print("البوت يعمل...")

app.run_polling()