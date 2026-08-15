import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix=".", intents=intents)

# ================= EVENTS =================

@bot.event
async def on_ready():
    await bot.tree.sync()
    print("Bot ligado e comandos sincronizados com sucesso!")

@bot.event
async def on_member_join(member: discord.Member):
    canal = bot.get_channel(1535697806428471446)
    if canal:
        await canal.send(f"{member.mention} entrou no servidor!")

# ================= COMANDOS DE BARRA (SLASH COMMANDS) =================

@bot.tree.command(name="ajuda", description="Mostra os comandos do bot")
async def ajuda(interaction: discord.Interaction):
    embed = discord.Embed(
        title="📚 Comandos do Bot",
        description="Confira os comandos disponíveis:",
        color=discord.Color.blue()
    )
    embed.add_field(name="/ping", value="Verifica se o bot está online.", inline=False)
    embed.add_field(name="/avatar", value="Mostra a imagem de perfil do usuário.", inline=False)
    embed.add_field(name="/regras", value="Exibe as regras do servidor.", inline=False)
    embed.add_field(name="/somar", value="Soma dois números.", inline=False)
    embed.add_field(name="/registro", value="Abre o painel de registro RP.", inline=False)
    
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="ping", description="Verifica a latência do bot")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(f"Pong! {interaction.user.mention}")

@bot.tree.command(name="avatar", description="Mostra o avatar de um usuário")
async def avatar(interaction: discord.Interaction, usuario: discord.Member = None):
    target = usuario or interaction.user
    avatar_url = target.avatar.url if target.avatar else target.default_avatar.url
    await interaction.response.send_message(avatar_url)

@bot.tree.command(name="regras", description="Exibe as regras do servidor")
async def regras(interaction: discord.Interaction):
    embed = discord.Embed(
        title="📚 Regras do Servidor",
        description="Confira as regras e diretrizes em <#1534681837870383334>.",
        color=discord.Color.yellow()
    )
    embed.set_footer(text="Desenvolvido pela equipe")
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="somar", description="Soma dois números inteiros")
async def somar(interaction: discord.Interaction, num1: int, num2: int):
    resultado = num1 + num2
    await interaction.response.send_message(f"A soma entre {num1} e {num2} é igual a **{resultado}**.")

# --- COMANDOS DE MODERAÇÃO ---

@bot.tree.command(name="banir", description="Bane um membro do servidor")
async def ban(interaction: discord.Interaction, usuario: discord.Member):
    if not interaction.user.guild_permissions.ban_members:
        await interaction.response.send_message("Você não tem permissão para banir membros.", ephemeral=True)
        return

    await usuario.ban()
    await interaction.response.send_message(f"O usuário {usuario.mention} foi banido com sucesso.")

@bot.tree.command(name="kick", description="Expulsa um membro do servidor")
async def kick(interaction: discord.Interaction, usuario: discord.Member):
    if not interaction.user.guild_permissions.kick_members:
        await interaction.response.send_message("Você não tem permissão para expulsar membros.", ephemeral=True)
        return

    await usuario.kick()
    await interaction.response.send_message(f"O usuário {usuario.mention} foi expulso do servidor.")

# ================= REGISTRO MODAL (UI) =================

class RegistroModal(discord.ui.Modal, title="Registro RP"):
    nome_roblox = discord.ui.TextInput(
        label="Nome do Roblox",
        placeholder="Digite seu nome no Roblox",
        required=True
    )
    id_roblox = discord.ui.TextInput(
        label="ID do Roblox",
        placeholder="Digite seu ID",
        required=True
    )

    async def on_submit(self, interaction: discord.Interaction):
        await interaction.response.send_message(
            f"✅ **Registro realizado com sucesso!**\n"
            f"👤 **Roblox:** {self.nome_roblox.value}\n"
            f"🆔 **ID:** {self.id_roblox.value}",
            ephemeral=True
        )

class RegistroView(discord.ui.View):
    @discord.ui.button(label="Registrar", style=discord.ButtonStyle.green, emoji="📝")
    async def registrar(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(RegistroModal())

@bot.tree.command(name="registro", description="Abre o formulário de registro RP")
async def registro(interaction: discord.Interaction):
    await interaction.response.send_message("📝 **Faça seu registro abaixo:**", view=RegistroView())

# ================= INICIALIZAÇÃO =================

bot.run(os.getenv("DISCORD_TOKEN"))
