# WhatsApp Bot with Twilio

A Python-based WhatsApp bot built with Twilio that helps you save, manage, and track messages/tasks with status tracking and design mode for planning.

## Features

✅ **Save & Manage Messages** - Store messages and tasks
✅ **Status Tracking** - Mark messages as designing, in-progress, or completed
✅ **Remove from View** - Archive or delete messages
✅ **Design Mode** - Planning mode for designing projects
✅ **SQLite Database** - Local storage for messages
✅ **Command-based Interface** - Easy-to-use commands via WhatsApp

## Prerequisites

- Python 3.8+
- Twilio Account (free trial available at https://www.twilio.com/)
- WhatsApp Business Account (or test with Twilio sandbox)
- pip (Python package manager)

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/nkeonyesimeon-collab/Whatsapp-bot-.git
cd Whatsapp-bot-
```

### 2. Create Virtual Environment

```bash
# On macOS/Linux
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

```bash
cp .env.example .env
```

Edit `.env` and add your Twilio credentials:

```
TWILIO_ACCOUNT_SID=your_account_sid_here
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_WHATSAPP_NUMBER=whatsapp:+1234567890
FLASK_ENV=development
FLASK_DEBUG=True
PORT=5000
```

### 5. Get Twilio Credentials

1. Sign up at https://www.twilio.com/
2. Go to **Console Dashboard**
3. Copy your **Account SID** and **Auth Token**
4. Get your Twilio WhatsApp sandbox number

### 6. Set Up WhatsApp Sandbox (for testing)

1. Go to Twilio Console → **Messaging** → **Try it out** → **Send a WhatsApp message**
2. Follow the setup wizard
3. You'll get a sandbox number like `whatsapp:+1234567890`
4. Send `join [code]` to the sandbox number to enable your phone

## Running the Bot

### Local Development

```bash
python main.py
```

The server will start at `http://localhost:5000`

### Expose Local Server (for Twilio Webhook)

Twilio needs to reach your webhook. Use ngrok:

```bash
# Install ngrok from https://ngrok.com/
ngrok http 5000
```

This gives you a public URL like: `https://abc123.ngrok.io`

### Configure Webhook in Twilio

1. Go to **Twilio Console** → **Messaging** → **WhatsApp Sandbox Settings**
2. Set **When a message comes in** to:
   ```
   https://your-ngrok-url/webhook
   ```
3. Save

## Bot Commands

Send these commands via WhatsApp:

```
/save [message]          - Save a message or task
/list                    - Show all active messages
/status                  - Check message statuses
/mark [id] [status]      - Mark message (designing, in-progress, completed)
/remove [id]             - Remove message from view
/design [on/off]         - Toggle design mode
/help                    - Show all commands
```

## Usage Examples

### Save a task
```
/save Design the homepage
```
**Bot responds:** ✅ Message saved! (ID: 1)

### View all tasks
```
/list
```
**Bot responds:** List of all active messages with IDs

### Mark task as in-progress
```
/mark 1 in-progress
```
**Bot responds:** ⚙️ Message 1 marked as 'in-progress'.

### Remove from view
```
/remove 1
```
**Bot responds:** 🗑️ Message 1 removed from view.

### Enable design mode
```
/design on
```
**Bot responds:** 🎨 Design mode enabled!

## Project Structure

```
whatsapp-bot/
├── main.py              # Flask app & Twilio webhook
├── message_handler.py   # Bot logic & command processing
├── database.py          # SQLite database functions
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variables template
├── .gitignore           # Git ignore file
└── README.md            # This file
```

## Database Schema

### messages table
- `id` - Message ID (auto-increment)
- `phone_number` - User's phone
- `message_text` - The message content
- `status` - Message status (active, designing, in-progress, completed, removed)
- `mode` - User mode (normal, design)
- `created_at` - Creation timestamp
- `updated_at` - Last update timestamp

### users table
- `id` - User ID
- `phone_number` - User's phone (unique)
- `created_at` - Account creation timestamp

## Deployment

### Heroku

1. Install Heroku CLI
2. Create `Procfile`:
   ```
   web: python main.py
   ```
3. Deploy:
   ```bash
   heroku create your-app-name
   heroku config:set TWILIO_ACCOUNT_SID=your_sid
   heroku config:set TWILIO_AUTH_TOKEN=your_token
   heroku config:set TWILIO_WHATSAPP_NUMBER=whatsapp:+1234567890
   git push heroku main
   ```

### Update Twilio Webhook
Set webhook to: `https://your-app-name.herokuapp.com/webhook`

## Troubleshooting

### "Module not found" error
```bash
pip install -r requirements.txt
```

### Webhook not receiving messages
- Check ngrok is running
- Verify webhook URL in Twilio Console
- Check Flask app logs

### "Invalid Twilio credentials"
- Double-check Account SID and Auth Token
- Ensure they're in `.env` file

### Messages not being saved
- Check SQLite database permissions
- Verify `whatsapp_bot.db` exists
- Check database.py functions

## Next Steps

- 🔧 Add more commands
- 📊 Integrate with external APIs
- 🤖 Add NLP for smart responses
- 💾 Migrate to PostgreSQL
- 📱 Build a web dashboard

## License

MIT License - feel free to use this project!

## Support

For Twilio help: https://www.twilio.com/docs/whatsapp
For Flask help: https://flask.palletsprojects.com/

---

**Happy coding! 🚀**
