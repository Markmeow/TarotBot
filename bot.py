import discord
import random
import os
from discord.ext import commands
from discord import app_commands
from discord.ui import View, Button

# ----- VIEW ปุ่มทั้งหมด -----
class TarotView(View):
    def __init__(self):
        super().__init__(timeout=None)

        # ปุ่มหลัก
        self.add_item(Button(label="🔄 สุ่มใหม่", style=discord.ButtonStyle.primary, custom_id="reshuffle"))
        self.add_item(Button(label="📘 ความหมาย", style=discord.ButtonStyle.secondary, custom_id="meaning"))

        # ปุ่มหมวดหมู่
        self.add_item(Button(label="❤️ ความรัก", style=discord.ButtonStyle.success, custom_id="love"))
        self.add_item(Button(label="💼 งาน", style=discord.ButtonStyle.success, custom_id="career"))
        self.add_item(Button(label="💰 การเงิน", style=discord.ButtonStyle.success, custom_id="money"))

        # YES / NO
        self.add_item(Button(label="🔮 Yes / No", style=discord.ButtonStyle.danger, custom_id="yesno"))


# ===== BOT START =====
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)
tree = bot.tree

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")


# ----- DECK -----
tarot_cards = [
    # Major Arcana 0–21
    ("The Fool", "การเริ่มต้นใหม่ โอกาสใหม่", "https://www.sacred-texts.com/tarot/pkt/img/ar00.jpg"),
    ("The Magician", "พลังสร้างสรรค์ การควบคุม", "https://www.sacred-texts.com/tarot/pkt/img/ar01.jpg"),
    ("The High Priestess", "ลางสังหรณ์ ความลับ", "https://www.sacred-texts.com/tarot/pkt/img/ar02.jpg"),
    ("The Empress", "ความอุดมสมบูรณ์ การเติบโต", "https://www.sacred-texts.com/tarot/pkt/img/ar03.jpg"),
    ("The Emperor", "อำนาจ ความมั่นคง", "https://www.sacred-texts.com/tarot/pkt/img/ar04.jpg"),
    ("The Hierophant", "ความรู้ ความเชื่อ", "https://www.sacred-texts.com/tarot/pkt/img/ar05.jpg"),
    ("The Lovers", "ความรัก ตัวเลือกสำคัญ", "https://www.sacred-texts.com/tarot/pkt/img/ar06.jpg"),
    ("The Chariot", "ชัยชนะ ความมุ่งมั่น", "https://www.sacred-texts.com/tarot/pkt/img/ar07.jpg"),
    ("Strength", "ความกล้า ความใจเย็น", "https://www.sacred-texts.com/tarot/pkt/img/ar08.jpg"),
    ("The Hermit", "การค้นหาความจริง", "https://www.sacred-texts.com/tarot/pkt/img/ar09.jpg"),
    ("Wheel of Fortune", "โชคชะตา การเปลี่ยนแปลง", "https://www.sacred-texts.com/tarot/pkt/img/ar10.jpg"),
    ("Justice", "ความยุติธรรม การตัดสินใจ", "https://www.sacred-texts.com/tarot/pkt/img/ar11.jpg"),
    ("The Hanged Man", "การหยุดชะงัก มุมมองใหม่", "https://www.sacred-texts.com/tarot/pkt/img/ar12.jpg"),
    ("Death", "จบสิ้น เริ่มต้นใหม่", "https://www.sacred-texts.com/tarot/pkt/img/ar13.jpg"),
    ("Temperance", "ความพอดี สมดุล", "https://www.sacred-texts.com/tarot/pkt/img/ar14.jpg"),
    ("The Devil", "ความยึดติด สิ่งล่อลวง", "https://www.sacred-texts.com/tarot/pkt/img/ar15.jpg"),
    ("The Tower", "เหตุไม่คาดคิด การเปลี่ยนแปลงแรง", "https://www.sacred-texts.com/tarot/pkt/img/ar16.jpg"),
    ("The Star", "ความหวัง การฟื้นฟู", "https://www.sacred-texts.com/tarot/pkt/img/ar17.jpg"),
    ("The Moon", "ความสับสน ความฝัน", "https://www.sacred-texts.com/tarot/pkt/img/ar18.jpg"),
    ("The Sun", "ความสุข ความสำเร็จ", "https://www.sacred-texts.com/tarot/pkt/img/ar19.jpg"),
    ("Judgement", "การตื่นรู้ การเปลี่ยนใจ", "https://www.sacred-texts.com/tarot/pkt/img/ar20.jpg"),
    ("The World", "ความสมบูรณ์ จบสเตจหนึ่ง", "https://www.sacred-texts.com/tarot/pkt/img/ar21.jpg"),

    # Swords (ไม้ดาบ)
    ("Ace of Swords", "ความคิดใหม่ การตัดสินใจ", "https://www.sacred-texts.com/tarot/pkt/img/swac.jpg"),
    ("Two of Swords", "ลังเล ปิดใจ", "https://www.sacred-texts.com/tarot/pkt/img/sw02.jpg"),
    ("Three of Swords", "ความเสียใจ เจ็บปวด", "https://www.sacred-texts.com/tarot/pkt/img/sw03.jpg"),
    ("Four of Swords", "พักผ่อน ฟื้นตัว", "https://www.sacred-texts.com/tarot/pkt/img/sw04.jpg"),
    ("Five of Swords", "ความขัดแย้ง", "https://www.sacred-texts.com/tarot/pkt/img/sw05.jpg"),
    ("Six of Swords", "เดินออกจากปัญหา", "https://www.sacred-texts.com/tarot/pkt/img/sw06.jpg"),
    ("Seven of Swords", "ลับ ๆ ล่อ ๆ", "https://www.sacred-texts.com/tarot/pkt/img/sw07.jpg"),
    ("Eight of Swords", "ติดขัด กลัว", "https://www.sacred-texts.com/tarot/pkt/img/sw08.jpg"),
    ("Nine of Swords", "ความเครียด กังวล", "https://www.sacred-texts.com/tarot/pkt/img/sw09.jpg"),
    ("Ten of Swords", "จบสิ้น เจ็บหนัก", "https://www.sacred-texts.com/tarot/pkt/img/sw10.jpg"),
    ("Page of Swords", "ข่าว ความคิดใหม่", "https://www.sacred-texts.com/tarot/pkt/img/swpa.jpg"),
    ("Knight of Swords", "รวดเร็ว เร่งรีบ", "https://www.sacred-texts.com/tarot/pkt/img/swkng.jpg"),
    ("Queen of Swords", "เหตุผล ตรงไปตรงมา", "https://www.sacred-texts.com/tarot/pkt/img/swqn.jpg"),
    ("King of Swords", "ปัญญา การวิเคราะห์", "https://www.sacred-texts.com/tarot/pkt/img/swkg.jpg"),

    # Cups (ถ้วย)
    ("Ace of Cups", "ความรักใหม่ ความสุข", "https://www.sacred-texts.com/tarot/pkt/img/cp01.jpg"),
    ("Two of Cups", "ความสัมพันธ์ดี คู่รัก", "https://www.sacred-texts.com/tarot/pkt/img/cp02.jpg"),
    ("Three of Cups", "เฉลิมฉลอง มิตรภาพ", "https://www.sacred-texts.com/tarot/pkt/img/cp03.jpg"),
    ("Four of Cups", "เบื่อ ไม่สนใจ", "https://www.sacred-texts.com/tarot/pkt/img/cp04.jpg"),
    ("Five of Cups", "เสียใจ ผิดหวัง", "https://www.sacred-texts.com/tarot/pkt/img/cp05.jpg"),
    ("Six of Cups", "ความทรงจำเก่า", "https://www.sacred-texts.com/tarot/pkt/img/cp06.jpg"),
    ("Seven of Cups", "ตัวเลือกเยอะ สับสน", "https://www.sacred-texts.com/tarot/pkt/img/cp07.jpg"),
    ("Eight of Cups", "เดินจากสิ่งไม่เติมเต็ม", "https://www.sacred-texts.com/tarot/pkt/img/cp08.jpg"),
    ("Nine of Cups", "ความสมหวัง", "https://www.sacred-texts.com/tarot/pkt/img/cp09.jpg"),
    ("Ten of Cups", "ครอบครัวมีความสุข", "https://www.sacred-texts.com/tarot/pkt/img/cp10.jpg"),
    ("Page of Cups", "ข่าวดีด้านรัก", "https://www.sacred-texts.com/tarot/pkt/img/cppa.jpg"),
    ("Knight of Cups", "โรแมนติก", "https://www.sacred-texts.com/tarot/pkt/img/cpkng.jpg"),
    ("Queen of Cups", "อ่อนโยน เข้าใจผู้อื่น", "https://www.sacred-texts.com/tarot/pkt/img/cpqn.jpg"),
    ("King of Cups", "มั่นคงทางอารมณ์", "https://www.sacred-texts.com/tarot/pkt/img/cpkg.jpg"),

    # Wands (ไม้เท้า)
    ("Ace of Wands", "แรงบันดาลใจ เริ่มใหม่", "https://www.sacred-texts.com/tarot/pkt/img/wd01.jpg"),
    ("Two of Wands", "วางแผน อนาคต", "https://www.sacred-texts.com/tarot/pkt/img/wd02.jpg"),
    ("Three of Wands", "ความก้าวหน้า", "https://www.sacred-texts.com/tarot/pkt/img/wd03.jpg"),
    ("Four of Wands", "งานฉลอง", "https://www.sacred-texts.com/tarot/pkt/img/wd04.jpg"),
    ("Five of Wands", "การแข่งขัน", "https://www.sacred-texts.com/tarot/pkt/img/wd05.jpg"),
    ("Six of Wands", "ชัยชนะ ยอมรับ", "https://www.sacred-texts.com/tarot/pkt/img/wd06.jpg"),
    ("Seven of Wands", "ยืนหยัดปกป้องตนเอง", "https://www.sacred-texts.com/tarot/pkt/img/wd07.jpg"),
    ("Eight of Wands", "เร็ว ข่าวดี", "https://www.sacred-texts.com/tarot/pkt/img/wd08.jpg"),
    ("Nine of Wands", "เหนื่อยแต่ยังสู้", "https://www.sacred-texts.com/tarot/pkt/img/wd09.jpg"),
    ("Ten of Wands", "ภาระหนัก", "https://www.sacred-texts.com/tarot/pkt/img/wd10.jpg"),
    ("Page of Wands", "ข่าวดี การเริ่มต้น", "https://www.sacred-texts.com/tarot/pkt/img/wdpa.jpg"),
    ("Knight of Wands", "ผจญภัย กล้าหาญ", "https://www.sacred-texts.com/tarot/pkt/img/wdkng.jpg"),
    ("Queen of Wands", "มั่นใจ เสน่ห์", "https://www.sacred-texts.com/tarot/pkt/img/wdqn.jpg"),
    ("King of Wands", "ผู้นำ วิสัยทัศน์", "https://www.sacred-texts.com/tarot/pkt/img/wdkg.jpg"),

    # Pentacles (เหรียญ)
    ("Ace of Pentacles", "โอกาสด้านการเงิน", "https://www.sacred-texts.com/tarot/pkt/img/pe01.jpg"),
    ("Two of Pentacles", "จัดการหลายเรื่อง", "https://www.sacred-texts.com/tarot/pkt/img/pe02.jpg"),
    ("Three of Pentacles", "ทำงานร่วมกัน", "https://www.sacred-texts.com/tarot/pkt/img/pe03.jpg"),
    ("Four of Pentacles", "ยึดติด การป้องกัน", "https://www.sacred-texts.com/tarot/pkt/img/pe04.jpg"),
    ("Five of Pentacles", "การเงินติดขัด", "https://www.sacred-texts.com/tarot/pkt/img/pe05.jpg"),
    ("Six of Pentacles", "การให้และรับ", "https://www.sacred-texts.com/tarot/pkt/img/pe06.jpg"),
    ("Seven of Pentacles", "รอผล การลงทุน", "https://www.sacred-texts.com/tarot/pkt/img/pe07.jpg"),
    ("Eight of Pentacles", "ฝึกฝน ขยัน", "https://www.sacred-texts.com/tarot/pkt/img/pe08.jpg"),
    ("Nine of Pentacles", "ความมั่งคั่ง", "https://www.sacred-texts.com/tarot/pkt/img/pe09.jpg"),
    ("Ten of Pentacles", "ครอบครัวมั่นคง", "https://www.sacred-texts.com/tarot/pkt/img/pe10.jpg"),
    ("Page of Pentacles", "ข่าวดีด้านงาน/เงิน", "https://www.sacred-texts.com/tarot/pkt/img/pepa.jpg"),
    ("Knight of Pentacles", "มั่นคง ขยัน", "https://www.sacred-texts.com/tarot/pkt/img/pekng.jpg"),
    ("Queen of Pentacles", "อ่อนโยน ดูแลบ้าน", "https://www.sacred-texts.com/tarot/pkt/img/peqn.jpg"),
    ("King of Pentacles", "ร่ำรวย สำเร็จ", "https://www.sacred-texts.com/tarot/pkt/img/pekg.jpg"),
]


# YES / NO
yesno_answers = [
    ("✔ YES", "โอกาสสูงมาก", discord.Color.green()),
    ("❌ NO", "ยังไม่ใช่ตอนนี้", discord.Color.red()),
    ("❓ MAYBE", "สถานการณ์ยังไม่นิ่ง รอดูเพิ่ม", discord.Color.yellow())
]


# ----- BOT READY -----
@bot.event
async def on_ready():
    await tree.sync()
    print(f"🔮 Tarot Bot พร้อมใช้งานแล้วในชื่อ {bot.user}")


# ----- RANDOM TAROT -----
def random_tarot():
    return random.choice(tarot_cards)


# ----- INTERACTION HANDLER -----
@bot.event
async def on_interaction(interaction: discord.Interaction):
    if not interaction.data:
        return

    cid = interaction.data.get("custom_id")

    # ====== ปุ่มสุ่มใหม่ ======
    if cid == "reshuffle":
        name, meaning, img = random_tarot()

        embed = discord.Embed(
            title=f"🔮 ไพ่ของคุณคือ: {name}",
            description=f"ความหมาย: {meaning}",
            color=discord.Color.gold()
        )
        embed.set_image(url=img)

        await interaction.response.edit_message(embed=embed, view=TarotView())

    # ====== ความรัก ======
    elif cid == "love":
        name, meaning, img = random_tarot()

        msg = f"❤️ **คำทำนายด้านความรัก:**\n• {meaning}"
        embed = discord.Embed(title=f"❤️ ไพ่รักของคุณคือ: {name}", description=msg, color=discord.Color.red())
        embed.set_image(url=img)

        await interaction.response.edit_message(embed=embed, view=TarotView())

    # ====== การงาน ======
    elif cid == "career":
        name, meaning, img = random_tarot()

        msg = f"💼 **การงาน:**\n• {meaning}"
        embed = discord.Embed(title=f"💼 ไพ่การงานของคุณคือ: {name}", description=msg, color=discord.Color.blue())
        embed.set_image(url=img)

        await interaction.response.edit_message(embed=embed, view=TarotView())

    # ====== การเงิน ======
    elif cid == "money":
        name, meaning, img = random_tarot()

        msg = f"💰 **การเงิน:**\n• {meaning}"
        embed = discord.Embed(title=f"💰 ไพ่การเงินของคุณคือ: {name}", description=msg, color=discord.Color.gold())
        embed.set_image(url=img)

        await interaction.response.edit_message(embed=embed, view=TarotView())

    # ====== YES / NO ======
    elif cid == "yesno":
        ans, detail, c = random.choice(yesno_answers)

        embed = discord.Embed(title=f"🔮 คำตอบคือ: {ans}", description=detail, color=c)
        await interaction.response.edit_message(embed=embed, view=TarotView())

    # ====== ความหมายไพ่ทั้งหมด ======
    elif cid == "meaning":
        await interaction.response.send_message(
            "📘 ความหมายไพ่ Rider-Waite (ต้นฉบับ): https://www.sacred-texts.com/tarot/pkt/index.htm",
            ephemeral=True
        )


# ----- SLASH COMMAND -----
@tree.command(name="tarot", description="สุ่มไพ่ทาโรต์ 1 ใบ พร้อมปุ่มเลือกหมวด")
async def tarot_command(interaction: discord.Interaction):

    name, meaning, img = random_tarot()

    embed = discord.Embed(
        title=f"🔮 ไพ่ของคุณคือ: {name}",
        description=f"ความหมาย: {meaning}",
        color=discord.Color.purple()
    )
    embed.set_image(url=img)

    await interaction.response.send_message(embed=embed, view=TarotView())

# ----- RUN BOT -----
if __name__ == "__main__":
    if DISCORD_TOKEN is None:
        print("⚠️ ERROR: DISCORD_TOKEN ไม่ถูกตั้งค่าใน Environment Variables")
    else:
        try:
            bot.run(DISCORD_TOKEN)
        except Exception as e:
            print(f"❌ FATAL ERROR: {e}")
