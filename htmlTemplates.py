css = '''
<style>
.chat-message {
    padding: 1.5rem;
    border-radius: 0.5rem;
    margin-bottom: 1rem;
    display: flex;
    align-items: flex-start;
    gap: 1rem;
    background-color: #2b313e;
    color: #fff;
}

.chat-message.bot {
    background-color: #475063;
}

.chat-message.user {
    background-color: #2b313e;
}

.chat-message .avatar {
    flex-shrink: 0;
    width: 64px;
    height: 64px;
}

.chat-message .avatar img {
    width: 64px;
    height: 64px;
    border-radius: 50%;
    object-fit: cover;
}

.chat-message .message {
    flex-grow: 1;
    padding: 0 0.5rem;
    word-wrap: break-word;
    overflow-wrap: break-word;
    white-space: pre-wrap;
}
</style>
'''

bot_template = '''
<div class="chat-message bot">
    <div class="avatar">
        <img src="file:///E:/ask-multiple-pdfs/pngwing.com.png" alt="Bot Avatar">
    </div>
    <div class="message">{{MSG}}</div>
</div>
'''

user_template = '''
<div class="chat-message user">
    <div class="avatar">
        <img src="file:///E:/ask-multiple-pdfs/human-icon-png-1903.png" alt="User Avatar">
    </div>    
    <div class="message">{{MSG}}</div>
</div>
'''