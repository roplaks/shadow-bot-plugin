import platform
from main import app
from core.filters import command

__help__ = "🖥 sysinfo / инфо — показывает системную информацию"

@app.on_message(command("sysinfo"))
async def sysinfo(_, m):
    info = (
        f"🖥 **Система:** {platform.system()}\n"
        f"💻 **Версия:** {platform.release()}\n"
        f"🐍 **Python:** {platform.python_version()}\n"
    )
    await m.edit(info)
