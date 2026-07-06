import os,random
from telegram import Update
from telegram.ext import Application,CommandHandler,MessageHandler,filters,ContextTypes
from messages import TEMPLATES
TOKEN=os.getenv("BOT_TOKEN")
names={}
async def start(update:Update,ctx:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام. دوست داری با چه اسمی صدات کنم؟")
async def save_name(update:Update,ctx):
    names[update.effective_chat.id]=update.message.text
    await update.message.reply_text("ثبت شد.")
async def stop(update:Update,ctx):
    await update.message.reply_text("ارسال پیام متوقف شد.")
async def tick(ctx):
    for cid,name in names.items():
        await ctx.bot.send_message(cid,random.choice(TEMPLATES).format(name=name))
app=Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start",start))
app.add_handler(CommandHandler("stop",stop))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND,save_name))
app.job_queue.run_repeating(tick,600,first=600)
app.run_polling()
