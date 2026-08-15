import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix=".", intents=intents)

@bot.event
async def on_ready():
    await bot.tree.sync()
    print("o bot foi ligado com sucesso")
    print("comandos sicronizados")


@bot.event
async def on_member_join(member: discord.Member):
    canal = bot.get_channel(1535697806428471446)
    await canal.send(f"{member.mention} entrou no canal")


@bot.command()
async def somar(ctx:commands.Context, num1:int, num2:int):
    resultado = num1 + num2
    await ctx.send(f"a soma entre {num1}e {num2}e igual a {resultado} ")


@bot.event
async def on_message(msg:discord.Message):
    if msg.author.bot:
        return
    await bot.process_commands(msg)
    #await msg.reply(f"o usuario{msg.author.mention} enviou uma mensagem no canal {msg.channel.name}")

@bot.command()
async def enviar_embed(ctx: commands.Context):
    embed = discord.Embed()
    embed.title = "bem vindo!"
    embed.description = "bem vindo ao servido complexo roleplay que se divirta-se com seus amigos"
    await ctx.reply(embed=embed)

    embed.set_footer(text="desenvolvido pelo edu")

    await ctx.reply(embed=embed)

@bot.command()
async def regras(ctx: commands.Context):
    embed = discord.Embed(
        title="📚 Ajuda para quem é novo",
        description=f"confira as regras em <#{1534681837870383334}>", 
        color=discord.Color.yellow()
    )

    embed.set_footer(text="Desenvolvido pelo Edu")

    await ctx.reply(embed=embed)

@bot.command()
async def ping(cxt):
    cxt.author.mention
    await cxt.send(f"pong! {cxt.author.mention} ")


@bot.tree.command(name="ajuda", description="mostra os comandos do bot")
async def ajuda(interaction: discord.Interaction):

    meu_embed = discord.Embed(
        title="📚 Comandos do bot",
        description="Confira os comandos disponíveis:",
        color=discord.Color.blue()
    )

    meu_embed.add_field(
        name="/ping",
        value="Verifica se o bot está online.",
        inline=False
    )

    meu_embed.add_field(
        name="/enviar_embed",
        value="Envia uma Embed.",
        inline=False
    )

    meu_embed.add_field(
        name="/somar",
        value="Soma dois números.",
        inline=False
    )

    await interaction.response.send_message(embed=meu_embed)



@bot.tree.command(name="avatar", description="mostra o avatar")
async def avatar(interaction: discord.Interaction):
    await interaction.response.send_message(interaction.user.avatar.url)

@bot.tree.command(name="nome", description="mostra o nome")
async def nome(interaction: discord.Interaction):
    await interaction.response.send_message(interaction.user.name)

@bot.tree.command(name="nome_do_servidor", description="mostra o nome do servidor")
async def servidor(interaction: discord.Interaction):
    await interaction.response.send_message(interaction.guild.name)


@bot.tree.command(name="membro", description="membro_nome")
async def nome_do_membro(interacation: discord.Interaction):
    await interacation.response.send_message(interacation.user.name)

@bot.tree.command(name="id", description="id_do_usuario")
async def id(interacation: discord.Interaction):
    await interacation.response.send_message(interacation.user.id)

@bot.tree.command(name="oi", description="oi seja bem vindo")
async def oi(interacation: discord.Interaction):
    await interacation.response.send_message("seja bem vindo")

@bot.tree.command(name="id_do_servidor", description="id do servidor")
async def id(interaction: discord.Interaction):
    await interaction.response.send_message(interaction.guild.id)

@bot.tree.command(name="apelido", description="apelido do usuario")
async def apelido(interaction: discord.Interaction):
    await interaction.response.send_message(interaction.user.nick)



@bot.tree.command(name="dono", description="dono do servidor")
async def dono(interaction: discord.Interaction):
    await interaction.response.send_message(interaction.guild.owner_id)

@bot.tree.command(name="mostrar_canal", description="mostra_o_canal")
async def canal(interaction: discord.Interaction):
    await interaction.response.send_message(interaction.channel)

@bot.tree.command(name="criador", description="que dia o serve foi criado")
async def criador(interaction: discord.Interaction):
    await interaction.response.send_message(str(interaction.guild.created_at))


@bot.tree.command(name="bt", description="nome do bot")
async def nome_bt(interaction: discord.Interaction):
    await interaction.response.send_message(bot.user.name)


@bot.tree.command(name="dizer", description="dizer oi")
async def dizer(interaction: discord.Interaction):
    await interaction.response.send_message(f"ola {interaction.user.mention}tudo bem ?")   

@bot.tree.command(name="banir", description="banir membro") 
async def ban(interaction: discord.Interaction, usuario: discord.Member):
    if not interaction.user.guild_permissions.ban_members:
        await interaction.response.send_message(
            "tu não tem permissão para banir"
        )
        return

    await usuario.ban()
    await interaction.response.send_message(
        f"o usuario {usuario.mention} foi banido"
    )

@bot.tree.command(name="kick", description="expulsa membros")
async def kick(interaction: discord.Interaction, usuario: discord.  Member):
    if not interaction.response.send_message:
     await interaction.response.send_message(
         "tu não tem permissão para expulsar"
     )   
     return

    await usuario.kick()

    await interaction.response.send_message(
        f"o usuario {usuario.mention} foi expulso so servido"
    )


@bot.tree.command(name="marca", description="marca um usuario")
async def marca(interaction: discord.Interaction, usuario: discord.Member):
    await interaction.response.send_message("usuario marcado")


@bot.tree.command(name="somar", description="somar de numeros")
async def somar (interaction: discord.Interaction, num1: int, num2: int):
    resultado = num1 + num2
    await interaction.response.send_message(f"a soma do numero {num1} e {num2} e igual a {resultado}")   

@bot.command()
async def mensagem(ctx, *, texto):
    embed = discord.Embed(
        title="Mensagem",
        description=texto,
        color=discord.Color.blue()
    )

    embed.set_footer(text=f"Mensagem enviada por {ctx.author}")

    await ctx.send(embed=embed)


@bot.command()
async def olaa(ctx):
    await ctx.send(f"ola tudo bem {ctx.author}")

@bot.command()
async def edu(ctx):
    await ctx.send(f"la tudo bem por ai {ctx.author.mention}")  

@bot.command()
async def servidor(ctx):
    await ctx.send(f"o dono do servido e o usuario {ctx.author.mention}")

@bot.command()
async def helpp(ctx):
    await ctx.send(f"o que foi pelo amor de deus {ctx.author.mention}")


@bot.tree.command(name="edu", description="eduzinho")
async def edu(interaction: discord.Interaction):  
    await interaction.response.send_message(f"oq foi {interaction.user.mention}")

@bot.command()
async def oq(ctx):
    await ctx.send(f"oq foi? {ctx.author.mention}")

@bot.command()
async def ajudaaa(ctx):
    embed = discord.Embed(
        title="ajuda", 
        description="ajudadndo vc", 
        color=discord.Color.blue()
    )

    embed.add_field(
        name=f"esse eo canal {ctx.channel.mention}", 
        value="canal", 
        inline=False
    )
    await ctx.send(embed=embed)

@bot.command()
async def infor(ctx):
    if ctx.author.guild_permissions.administrator:
        await ctx.send("vc e administrador")
    else:
        await ctx.send("vc n e administrador")

@bot.command()
async def adm(ctx):
    if ctx.author.guild_permissions.administrator:
        await ctx.send("vc e adm")
    else:
        await ctx.send("vc n e adm")

@bot.command()
async def userinfor(ctx, usuario: discord.Member, idade: int):
    embed = discord.Embed(
        title="informação", 
        description="suas informaçoes", 
        color=discord.Color.blue()
    )
    embed.add_field(
        name=f"qual seu nome? {usuario}", 
        value=usuario.name, 
        inline=False
    )
    embed.add_field(
            name=f"qual sua idade? {usuario}", 
            value=f"{idade} anos", 
            inline=False
    )
    await ctx.send(embed=embed)


@bot.command()
async def verificar_idade(ctx, idade: int):
    if idade >= 18:
        resultado = "maior de idade"
    else:
        resultado = "menor de idade"

    await ctx.send(resultado)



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

        nome = self.nome_roblox.value
        id_roblox = self.id_roblox.value

        await interaction.response.send_message(
            f"✅ Registro realizado!\n"
            f"👤 Roblox: {nome}\n"
            f"🆔 ID: {id_roblox}",
            ephemeral=True
        )


class RegistroView(discord.ui.View):

    @discord.ui.button(
        label="Registrar",
        style=discord.ButtonStyle.green,
        emoji="📝"
    )
    async def registrar(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):
        await interaction.response.send_modal(RegistroModal())


@bot.command()
async def registro(ctx):

    await ctx.send(
        "📝 **Faça seu registro abaixo:**",
        view=RegistroView()
    )

@bot.command()
async def reg(ctx):
    rg =(154875)
    await ctx.send(f"ola usuario {ctx.author.name} seu rg e {rg}")  

bot.run(os.getenv("DISCORD_TOKEN"))
