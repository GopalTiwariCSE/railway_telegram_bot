import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

# Railway से environment variable लें
BOT_TOKEN = os.environ.get("8392466925:AAH0hKiEO0zz5y8GVrquO9yfxo3RH-c719w")
GOOGLE_FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSfywJ8HE1OsesPtvwPgY02m0HBdBnsbxrfRh6e9i3L6RO5ygw/viewform?usp=sharing&ouid=113259293863920028727"
UPI_ID = "8439890504@fam"

# Logging setup
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command"""
    user = update.effective_user
    welcome_text = f"""
Namaste {user.first_name}! 👋

🤖 **StudyNest Bot** - Railway.app पर 24/7 Active!

📚 **Available Commands:**
/start  - Welcome message
/help   - Help & guidance  
/notes  - Study material information
/form   - Fill Google Form for notes
/pay    - Payment details
/status - Bot status check

📞 **Contact Admin:** @studynest_admin

_✅ 24/7 Online | ✅ Fast Response | ✅ Secure_
"""
    await update.message.reply_text(welcome_text, parse_mode='Markdown')
    logger.info(f"New user: {user.first_name} ({user.id})")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /help command"""
    help_text = """
📖 **StudyNest Help Center**

🔸 **How to Get Notes:**
1. Use `/form` to fill Google Form
2. Use `/pay` for payment instructions  
3. Complete payment via UPI
4. Share Transaction ID in form
5. Receive notes within 24 hours

🔸 **Available Subjects:**
• Physics (JEE/NEET/Boards)
• Chemistry (JEE/NEET/Boards)
• Mathematics (JEE/Boards)
• Biology (NEET/Boards)

🔸 **Payment Methods:**
• UPI: `8439890504@fam`
• QR Code available via /pay

⏰ **Support:** 24/7 on Railway.app
"""
    await update.message.reply_text(help_text, parse_mode='Markdown')

async def notes_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /notes command"""
    notes_text = """
📚 **StudyNest Premium Notes**

✅ **Features:**
• High-quality PDF notes
• Chapter-wise organization
• Previous Year Questions (PYQs)
• Short tricks & formulas
• Revision notes
• Solved examples

✅ **Subjects Coverage:**
• **Physics:** Mechanics, Optics, Modern Physics
• **Chemistry:** Organic, Inorganic, Physical
• **Mathematics:** Calculus, Algebra, Geometry
• **Biology:** Botany, Zoology, Human Physiology

✅ **Exam Specific:**
• JEE Mains & Advanced
• NEET UG
• CBSE Boards (Class 11 & 12)

🎯 **Benefits:**
• Time saving
• Better understanding
• Higher marks guarantee
• 24/7 support on Railway

_Use `/form` to order notes now!_
"""
    await update.message.reply_text(notes_text, parse_mode='Markdown')

async def form_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /form command"""
    keyboard = [[InlineKeyboardButton("📝 Open Google Form", url=GOOGLE_FORM_URL)]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    form_text = """
📋 **Google Form Instructions**

🔸 **Step-by-Step Process:**
1. Click button below to open form
2. Fill your personal details
3. Select required subjects
4. Choose exam (JEE/NEET/Boards)
5. Complete payment using `/pay`
6. Enter Transaction ID in form
7. Submit the form

🔸 **Required Information:**
• Full Name
• Class (11th/12th)
• Mobile Number
• Email ID
• Subjects needed
• Transaction ID (after payment)

⏰ **Delivery Time:** 24 hours after verification

✅ **Platform:** Railway.app (24/7 Online)
"""
    
    await update.message.reply_text(
        form_text,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def pay_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /pay command"""
    payment_text = f"""
💳 **Payment Instructions**

💰 **UPI Details:**
• **UPI ID:** `{UPI_ID}`
• **Name:** StudyNest
• **Bank:** Any UPI App

📱 **Payment Steps:**
1. Open PhonePe/GPay/Paytm/Any UPI App
2. Send to UPI ID: `{UPI_ID}`
3. Amount: As per notes selected
4. Add Note: "StudyNest Notes"
5. **SAVE TRANSACTION ID**
6. Enter Transaction ID in Google Form

🔸 **Payment Verification:**
• Time: 2-4 hours
• Confirmation: Via Telegram/Email
• Receipt: Provided after verification

⚠️ **Important:**
• Always save payment screenshot
• Transaction ID is mandatory
• Fake payments will be reported

_After payment, use `/form` to submit Transaction ID_
"""
    await update.message.reply_text(payment_text, parse_mode='Markdown')

async def status_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /status command"""
    status_text = """
🤖 **Bot Status Report**

✅ **Status:** ONLINE 24/7
📍 **Platform:** Railway.app
⚡ **Uptime:** 99.9%
🔧 **Version:** 2.0
📊 **Requests:** Handling smoothly

🚀 **Features:**
• 24/7 Online on Railway
• Auto-restart on failure
• Secure & Fast
• No downtime

📞 **Support Active:** Yes
🔄 **Last Restart:** None (Continuous)

_StudyNest Bot - Always at your service!_
"""
    await update.message.reply_text(status_text, parse_mode='Markdown')

def main():
    """Main function to run bot"""
    # Check if token is set
    if not BOT_TOKEN:
        logger.error("❌ BOT_TOKEN not found!")
        print("ERROR: Please set BOT_TOKEN environment variable on Railway")
        print("Go to Railway Dashboard → Your Project → Variables → Add BOT_TOKEN")
        return
    
    # Create application
    app = Application.builder().token(BOT_TOKEN).build()
    
    # Add command handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("notes", notes_command))
    app.add_handler(CommandHandler("form", form_command))
    app.add_handler(CommandHandler("pay", pay_command))
    app.add_handler(CommandHandler("status", status_command))
    
    # Start bot
    logger.info("🚀 Starting StudyNest Bot on Railway.app...")
    print("\n" + "="*60)
    print("🤖 STUDY NEST BOT - RAILWAY.APP")
    print("="*60)
    print("✅ Bot initialized successfully!")
    print("📱 Telegram पर अपने bot पर जाएँ और /start भेजें")
    print("⚡ Platform: Railway.app (24/7 Online)")
    print("="*60 + "\n")
    
    app.run_polling()

if __name__ == "__main__":
    main()