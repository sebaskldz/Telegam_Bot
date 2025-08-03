import random
import json
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# === CONFIGURACIÓN ===
TOKEN = "8453834745:AAHU3X4nzE3J1K2EkC72b7Eld9dpoqNBq8s"

# === BASE DE PREGUNTAS ===
preguntas = [
    {
        "pregunta": "¿Quién escribió 'Cien años de soledad'?",
        "opciones": ["Mario Vargas Llosa", "Gabriel García Márquez", "Pablo Neruda", "Octavio Paz"],
        "respuesta": "Gabriel García Márquez"
    },
    {
        "pregunta": "¿Cuál es el país más grande del mundo?",
        "opciones": ["Canadá", "China", "Estados Unidos", "Rusia"],
        "respuesta": "Rusia"
    },
    {
        "pregunta": "¿Cuál es el símbolo químico del oro?",
        "opciones": ["Ag", "Au", "Gd", "Pt"],
        "respuesta": "Au"
    },
    {
        "pregunta": "¿En qué continente está Egipto?",
        "opciones": ["Asia", "África", "Europa", "América"],
        "respuesta": "África"
    },
    {
        "pregunta": "¿Qué planeta es el más cercano al Sol?",
        "opciones": ["Mercurio", "Venus", "Marte", "Tierra"],
        "respuesta": "Mercurio"
    }
]

# === DICCIONARIO DE PUNTAJES (en memoria) ===
puntajes = {}

# === FUNCIONES ===

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    usuario = update.effective_user.first_name
    await update.message.reply_text(f"Hola {usuario}! 👋\nBienvenido/a al Bot de Trivia de Cultura General 📚\nEscribí /pregunta para comenzar.")

async def pregunta(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    pregunta_actual = random.choice(preguntas)
    context.user_data['pregunta'] = pregunta_actual  # Guardamos la pregunta del usuario

    opciones = pregunta_actual["opciones"]
    random.shuffle(opciones)

    botones = [
        [InlineKeyboardButton(text=op, callback_data=op)] for op in opciones
    ]
    reply_markup = InlineKeyboardMarkup(botones)

    await update.message.reply_text(
        f"🧠 Pregunta:\n{pregunta_actual['pregunta']}",
        reply_markup=reply_markup
    )

async def respuesta(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    respuesta_usuario = query.data
    pregunta_actual = context.user_data.get('pregunta')

    if not pregunta_actual:
        await query.edit_message_text("Usá /pregunta para empezar una trivia.")
        return

    correcta = pregunta_actual["respuesta"]
    user_id = query.from_user.id
    nombre = query.from_user.first_name

    if respuesta_usuario == correcta:
        puntajes[user_id] = puntajes.get(user_id, 0) + 1
        await query.edit_message_text(f"✅ ¡Correcto, {nombre}!\nTu puntaje: {puntajes[user_id]}")
    else:
        await query.edit_message_text(f"❌ Incorrecto.\nLa respuesta correcta era: {correcta}\nTu puntaje: {puntajes.get(user_id, 0)}")

async def mi_puntaje(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    nombre = update.effective_user.first_name
    puntaje = puntajes.get(user_id, 0)
    await update.message.reply_text(f"🏅 {nombre}, tu puntaje actual es: {puntaje}")

# === MAIN ===

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("pregunta", pregunta))
    app.add_handler(CommandHandler("puntaje", mi_puntaje))
    app.add_handler(CallbackQueryHandler(respuesta))

    print("Bot corriendo... 🎮")
    app.run_polling()

if __name__ == "__main__":
    main()
