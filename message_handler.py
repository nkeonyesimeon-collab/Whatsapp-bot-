from database import (
    add_message, update_message_status, remove_message,
    get_active_messages, get_message_by_id
)

class WhatsAppBotHandler:
    """Handles message processing and bot logic."""
    
    def __init__(self):
        self.commands = {
            'save': self.save_message,
            'status': self.check_status,
            'remove': self.remove_from_view,
            'list': self.list_messages,
            'design': self.design_mode,
            'help': self.show_help,
            'mark': self.mark_message,
        }
    
    def process_message(self, phone_number, incoming_message):
        """Process incoming message and return response."""
        message = incoming_message.strip().lower()
        
        # Check if it's a command
        if message.startswith('/'):
            return self.handle_command(phone_number, message)
        else:
            # Save as a regular message
            return self.save_message(phone_number, incoming_message)
    
    def handle_command(self, phone_number, command_text):
        """Handle commands starting with /"""
        parts = command_text.split()
        command = parts[0][1:]  # Remove the /
        args = parts[1:] if len(parts) > 1 else []
        
        if command in self.commands:
            return self.commands[command](phone_number, args)
        else:
            return self.show_help(phone_number, [])
    
    def save_message(self, phone_number, args):
        """Save a message or task."""
        if isinstance(args, list) and len(args) > 0:
            message_text = ' '.join(args)
        else:
            message_text = args if isinstance(args, str) else ''
        
        if not message_text:
            return "❌ Please provide a message to save. Usage: /save Your message here"
        
        message_id = add_message(phone_number, message_text, status='active', mode='normal')
        return f"✅ Message saved! (ID: {message_id})\n📝 '{message_text}'"
    
    def check_status(self, phone_number, args):
        """Check the status of messages."""
        messages = get_active_messages(phone_number)
        
        if not messages:
            return "🗑️ No active messages found."
        
        response = "📊 Your Messages:\n\n"
        for msg_id, text, status, mode, created_at in messages:
            status_emoji = self.get_status_emoji(status)
            response += f"{status_emoji} [{msg_id}] {text}\n"
        
        response += "\n💡 Use /mark [id] [status] to update status.\nUse /remove [id] to delete."
        return response
    
    def list_messages(self, phone_number, args):
        """List all active messages."""
        return self.check_status(phone_number, args)
    
    def remove_from_view(self, phone_number, args):
        """Remove a message from view."""
        if len(args) == 0:
            return "❌ Please provide a message ID. Usage: /remove [id]"
        
        try:
            message_id = int(args[0])
            message = get_message_by_id(message_id)
            
            if not message:
                return "❌ Message not found."
            
            remove_message(message_id)
            return f"🗑️ Message {message_id} removed from view."
        except ValueError:
            return "❌ Invalid message ID. Please use a number."
    
    def design_mode(self, phone_number, args):
        """Toggle design mode for planning."""
        if len(args) == 0:
            return "🎨 Design Mode:\nUse /design on to enable design mode\nUse /design off to disable"
        
        mode = args[0].lower()
        if mode == 'on':
            return "🎨 Design mode enabled! Start planning and saving your ideas."
        elif mode == 'off':
            return "🎨 Design mode disabled."
        else:
            return "❌ Use 'on' or 'off'."
    
    def mark_message(self, phone_number, args):
        """Mark a message with a status."""
        if len(args) < 2:
            return "❌ Usage: /mark [id] [status]\nStatus options: designing, in-progress, completed"
        
        try:
            message_id = int(args[0])
            status = args[1].lower()
            
            valid_statuses = ['designing', 'in-progress', 'completed', 'active']
            if status not in valid_statuses:
                return f"❌ Invalid status. Options: {', '.join(valid_statuses)}"
            
            update_message_status(message_id, status)
            status_emoji = self.get_status_emoji(status)
            return f"{status_emoji} Message {message_id} marked as '{status}'."
        except ValueError:
            return "❌ Invalid message ID."
    
    def show_help(self, phone_number, args):
        """Show available commands."""
        help_text = """🤖 WhatsApp Bot Commands:

/save [message] - Save a message or task
/list - Show all active messages
/status - Check message statuses
/mark [id] [status] - Mark message (designing, in-progress, completed)
/remove [id] - Remove message from view
/design [on/off] - Toggle design mode
/help - Show this menu

Example:
/save Design the homepage
/mark 1 designing
/list"""
        return help_text
    
    def get_status_emoji(self, status):
        """Return emoji for status."""
        emojis = {
            'active': '📌',
            'designing': '🎨',
            'in-progress': '⚙️',
            'completed': '✅',
            'removed': '🗑️'
        }
        return emojis.get(status, '📝')
