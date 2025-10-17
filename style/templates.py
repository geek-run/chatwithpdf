import base64

def get_base64_image(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

# Load avatars
BOT_AVATAR = get_base64_image("images/pngwing.com.png")
USER_AVATAR = get_base64_image("images/human-icon-png-1903.png")

# Templates
BOT_TEMPLATE = f'''
<div class="chat-message bot">
    <div class="avatar">
        <img src="data:image/png;base64,{BOT_AVATAR}" alt="Bot Avatar">
    </div>
    <div class="message">{{{{MSG}}}}</div>
</div>
'''

USER_TEMPLATE = f'''
<div class="chat-message user">
    <div class="avatar">
        <img src="data:image/png;base64,{USER_AVATAR}" alt="User Avatar">
    </div>
    <div class="message">{{{{MSG}}}}</div>
</div>
'''
