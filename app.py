from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    server_name = "Magnum Reality Project"
    creation_date = datetime(2026, 6, 25).strftime("%d %B %Y")
    
    # SILAKAN GANTI LINK DISCORD DI BAWAH INI:
    discord_link = "https://discord.gg/4tURVKFYF"
    
    # SILAKAN GANTI NOMOR WA DI BAWAH INI (Awali dengan kode 62 tanpa spasi/+):
    wa_number = "6287774099728"
    wa_text = "Halo admin Magnum Reality Project, saya ingin bergabung ke komunitas!"
    wa_link = f"https://wa.me/{wa_number}?text={wa_text.replace(' ', '%20')}"
    
    return render_template('index.html', 
                           name=server_name, 
                           date=creation_date, 
                           discord=discord_link, 
                           whatsapp=wa_link)

if __name__ == '__main__':
    app.run(debug=True)
