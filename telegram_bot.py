import telegram
from telegram.helpers import escape_markdown
import os # Import os for checking file existence (good practice)
import aiohttp # Assuming you need aiohttp for async network requests if not using the built-in library methods

# FUNCTION SIGNATURE MODIFIED: Now accepts image_path as the first argument
async def send_telegram_message(image_path, caption_message, token, chat_id):
    """Sends the image along with the analysis text as a caption to the specified Telegram chat."""
    
    # 1. ESCAPE THE TEXT: This protects the caption from parsing errors.
    # The caption text (analysis) will be sent using MarkdownV2.
    escaped_caption_text = escape_markdown(caption_message, version=2) 
    
    # Check if the image file exists
    if not os.path.exists(image_path):
        # Fallback error message if the file is missing
        error_message = f"🚨 ERROR 🚨\n\nImage file not found at: `{image_path}`"
        
        # Send a plain text error message instead of failing completely
        try:
            bot = telegram.Bot(token=token)
            await bot.send_message(chat_id=chat_id, text=error_message, parse_mode='MarkdownV2')
        except Exception as e:
            print(f"Telegram Bot Error during fallback: {e}")
        return

    try:
        bot = telegram.Bot(token=token)
        
        # 2. SEND PHOTO: We use send_photo, and the text becomes the caption.
        with open(image_path, 'rb') as photo_file:
            await bot.send_photo(
                chat_id=chat_id, 
                photo=photo_file, 
                caption=escaped_caption_text, # The analysis is the caption
                parse_mode='MarkdownV2'      # Use MarkdownV2 for the caption
            )
        print("Image and analysis sent to Telegram successfully.")
        
    except Exception as e:
        print(f"Telegram Bot Error: {e}")